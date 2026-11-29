from collections import Counter

import numpy as np
from PIL import Image

from .io import id_token, load_json, load_yaml, number, read_csv, require, safe_file, sha1
from .labels import frames, read_mask


CARD_HINT = "Điền phiếu scenarios/S-02.yaml theo T2 trong GUIDE.md."
PACK_RESTORE_HINT = "Nếu pack thiếu hoặc đã thay đổi, clone lại repo vào thư mục mới theo README.md."


def count_group(value, group, keys, low=0, high=None):
    require(isinstance(value, dict) and value.keys() == set(keys),
            f"Nhóm {group} cần các trường {', '.join(keys)}. {CARD_HINT}")
    for key in keys:
        v = value[key]
        require(type(v) is int and v >= low and (high is None or v <= high),
                f"Điền giá trị hợp lệ cho {group}.{key}. {CARD_HINT}")


def check_card(root):
    card = load_yaml(root / "scenarios/S-02.yaml")
    require(isinstance(card, dict) and card.get("id") == "S-02" and card.get("purpose") == "train_only",
            f"Cần id S-02 và purpose train_only. {CARD_HINT}")
    for k in ("map", "special_case"):
        require(isinstance(card.get(k), str) and card[k].strip(),
                f"Điền {k} trong scenarios/S-02.yaml theo T2.")
    try:
        sun = number(card.get("sun_altitude_deg"))
    except (TypeError, ValueError) as error:
        raise ValueError(f"Điền góc cao mặt trời (sun_altitude_deg). {CARD_HINT}") from error
    require(-90 <= sun <= 90, f"Góc cao mặt trời phải từ −90 đến 90 độ. {CARD_HINT}")
    count_group(card.get("weather"), "weather", ("rain", "cloud", "fog"), high=100)
    count_group(card.get("density"), "density", ("vehicles", "walkers", "special_actors"))
    seed = card.get("scene_seed")
    require(type(seed) is int and seed >= 0, f"Điền seed sinh cảnh (scene_seed). {CARD_HINT}")
    camera = load_yaml(root / "configs/capture_car_0231.yaml")
    actual = card.get("camera")
    try:
        matches = isinstance(actual, dict) and actual.keys() == camera.keys() and all(
            number(actual[k]) == v for k, v in camera.items())
    except (TypeError, ValueError):
        matches = False
    require(matches, "Điền camera trong scenarios/S-02.yaml khớp configs/capture_car_0231.yaml (#0231).")
    for key, test in (("frames", lambda n: n == 200), ("pilot", lambda n: n <= 20)):
        count_group(card.get(key), key, ("runs", "per_run"), low=1)
        require(test(card[key]["runs"] * card[key]["per_run"]), f"Sai số frame trong {key}. {CARD_HINT}")
    return card


def flatten(value, prefix=""):
    result = {}
    for key, item in value.items():
        path = f"{prefix}{key}"
        if isinstance(item, dict):
            result.update(flatten(item, path + "."))
        else:
            result[path] = item
    return result


def compare_card(root, pack):
    card = flatten(check_card(root))
    run = pack / "sim/reference"
    applied = load_yaml(run / "applied.yaml")
    for field, values in applied["parameters"].items():
        ours = card.get(field)
        if ours != values["applied"] or values["fallback"] is not None:
            print(f'{field}: phiếu={ours}, requested={values["requested"]}, '
                  f'applied={values["applied"]}, fallback={values["fallback"]}')
    for row in load_json(run / "event.json"):
        print(f'{row["frame_id"]}: visible={row["visible"]}')


def matrix(value, shape):
    result = np.asarray(value, dtype=float)
    require(result.shape == shape and np.isfinite(result).all(), f"Cần ma trận hữu hạn {shape}")
    return result


def validate_sim(run):
    ids = frames(run)
    info = load_yaml(run / "applied.yaml")
    for key in ("renderer", "renderer_version", "rights_ref"):
        require(isinstance(info[key], str) and info[key].strip(), f"{run}: thiếu {key}")
    require(type(info["scene_seed"]) is int and info["scene_seed"] >= 0, "Sai seed sinh cảnh")
    required = {
        "map", "sun_altitude_deg", "weather.rain", "weather.cloud", "weather.fog",
        "density.vehicles", "density.walkers", "density.special_actors", "camera.x", "camera.z",
        "camera.pitch", "camera.fov", "camera.width", "camera.height",
    }
    require(required <= info["parameters"].keys(), f"{run}: thiếu tham số")
    for values in info["parameters"].values():
        require(set(values) == {"requested", "applied", "fallback"} and
                (values["fallback"] is None or values["fallback"] == values["applied"]),
                f"{run}: thông số requested/applied/fallback sai")
    objects = read_csv(run / "objects.csv", ("frame_id", "instance_id", "class", "projected_pixels"))
    pairs = [(row["frame_id"], int(row["instance_id"])) for row in objects]
    require(len(pairs) == len(set(pairs)) and all(frame in ids and 1 <= instance <= 65535
                                                for frame, instance in pairs),
            f"{run}: ID của objects.csv không hợp lệ")
    events = load_json(run / "event.json")
    require(Counter(row["frame_id"] for row in events) == Counter(ids)
            and all(0 <= number(row["visible"]) <= 1 for row in events), f"{run}: event.json sai")
    width, height = info["render_resolution"]
    require(type(width) is int and type(height) is int and width > 0 and height > 0,
            f"{run}: render_resolution sai")
    for frame in ids:
        with Image.open(run / "rgb" / f"{frame}.png") as image:
            require(image.format == "PNG" and image.size == (width, height) and image.mode == "RGB",
                    f"{frame}: RGB sai kiểu hoặc kích thước")
            image.verify()
        for folder in ("instance", "semantic", "depth_mm"):
            path = run / folder / f"{frame}.png"
            data = read_mask(path)
            require(data.shape == (height, width), f"{path}: sai kích thước")
            if folder == "semantic":
                require(set(np.unique(data)) <= {0, 1, 2, 3, 255}, f"{path}: ID semantic sai")
            if folder == "depth_mm":
                with Image.open(path) as image:
                    require(image.mode in ("I", "I;16") and data.min() >= 0 and data.max() <= 65535,
                            f"{path}: cần PNG uint16, đơn vị depth là mm")
        cam = load_json(run / "camera" / f"{frame}.json")
        intrinsics = matrix(cam["K"], (3, 3))
        extrinsics = matrix(cam["world_to_camera"], (4, 4))
        require(intrinsics[0, 0] > 0 and intrinsics[1, 1] > 0 and
                np.allclose(extrinsics[3], [0, 0, 0, 1]) and
                np.allclose(intrinsics[2], [0, 0, 1]), f"{frame}: hiệu chuẩn sai")
    return info


def validate_hashes(pack):
    rows = read_csv(pack / "SHA1SUMS.csv", ["file", "sha1"])
    entries = {row["file"]: row["sha1"] for row in rows}
    members = {p.relative_to(pack).as_posix() for p in pack.rglob("*")
               if p.is_file() and p.name not in ("SHA1SUMS.csv", ".DS_Store")}
    require(len(rows) == len(entries) and members == set(entries),
            f"SHA1SUMS.csv không phủ đúng pack. {PACK_RESTORE_HINT}")
    for name, digest in entries.items():
        require(sha1(safe_file(pack, name)) == digest, f"SHA1 không khớp: {name}. {PACK_RESTORE_HINT}")


def validate_pack(pack):
    # Imports here avoid a cycle with the KITTI calibration reader.
    from . import genai
    from .cvat import parse_xml, task_spec
    from .kitti import inventory
    from .labels import load_coco, load_filter_data

    info = load_yaml(pack / "pack.yaml")
    id_token(info["pack_id"])
    require(info["kind"] in ("class", "fixture"), "pack kind phải là class hoặc fixture")
    class_pack = info["kind"] == "class"
    validate_hashes(pack)
    captures = []
    for folder, count in (("sim/reference", 5), ("sim/pilot", 20)):
        run = pack / folder
        capture = validate_sim(run)
        captures.append(capture)
        ids = frames(run)
        require(len(ids) == count if folder.endswith("reference") else len(ids) <= count,
                f"{run}: sai số frame")
        if class_pack and folder.endswith("reference"):
            fov = capture["parameters"]["camera.fov"]
            require(fov["requested"] == 90 and fov["applied"] == 110, "Thiếu ca FOV 110 của T3")
    folder, name, images, classes = task_spec(pack, "road", check_images=True)
    require(not class_pack or len(images) == 12, "Road: sai số ảnh")
    parse_xml(folder / "prelabels.xml", name, images, classes)
    source = pack / "road/qc/v1.json"
    coco = load_coco(source, pilot=False)
    load_filter_data(source, coco)
    require(not class_pack or len(coco["images"]) == 120, "QC cần 120 ảnh")
    for row in coco["images"]:
        with Image.open(safe_file(pack / "road/qc/rgb", row["file_name"])) as image:
            require(image.size == (row["width"], row["height"]) and image.format == "PNG",
                    f"QC sai kích thước hoặc định dạng: {row['file_name']}")
    kit = list(inventory(pack / "kitti"))
    if class_pack:
        require(len(kit) == 13 and sum(not valid for _, _, _, valid in kit) == 1,
                "KITTI cần 12 triplet và một stem thiếu LiDAR")
        require(all(valid or missing == ["lidar"] for _, _, missing, valid in kit),
                "Triplet bị bỏ phải thiếu đúng LiDAR")
    genai.image_set(pack / genai.FALLBACK, 8, fixture=not class_pack)
    if class_pack:
        terms = read_csv(pack / "TOOL_TERMS_REF.csv", ("rights_ref", "item", "terms"))
        rights = {r["rights_ref"] for r in terms}
        require(all(row["rights_ref"] in rights for row in [info["road_qc"], *captures]),
                "Thiếu rights_ref cho dữ liệu mô phỏng")
        require("SD15" in rights and (pack / "LICENSES/SD15.md").is_file(), "Thiếu thông báo SD 1.5")
        read_csv(pack / "ATTRIBUTION.csv", ("file", "source", "author", "licence", "modifications"))
