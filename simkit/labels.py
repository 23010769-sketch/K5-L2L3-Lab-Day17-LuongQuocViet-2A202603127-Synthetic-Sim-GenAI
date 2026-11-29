from collections import Counter, defaultdict
import json
import zlib

import numpy as np
from PIL import Image

from .io import id_token, load_json, load_yaml, number, read_csv, require, write_csv, write_json

ROAD = ("person", "car", "bus")
CATEGORIES = [{"id": i, "name": name} for i, name in enumerate(ROAD, 1)]
FILTER_DATA = "v1_filter.bin"


def box_from_mask(mask):
    ys, xs = np.nonzero(mask)
    if not xs.size:
        return None
    return [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]


def coco_xywh(inclusive):
    if inclusive is None:
        return None
    x1, y1, x2, y2 = inclusive
    return [x1, y1, x2 - x1 + 1, y2 - y1 + 1]


def visibility(visible_pixels, projected_pixels):
    visible, projected = number(visible_pixels), number(projected_pixels)
    require(projected > 0 and 0 <= visible <= projected, "Diện tích chiếu hoặc pixel nhìn thấy sai")
    return visible / projected


def clip_box(box, width, height):
    x, y, w, h = map(number, box)
    left, top = max(0, x), max(0, y)
    clipped = [left, top, min(width, x + w) - left, min(height, y + h) - top]
    require(clipped[2] > 0 and clipped[3] > 0, "Box rỗng sau khi cắt")
    return clipped


def filter_config(path):
    cfg = load_yaml(path)
    hint = f"Kiểm tra {path} theo T4 trong GUIDE.md."
    road = cfg.get("road") if isinstance(cfg, dict) else None
    require(isinstance(road, dict) and all(road.get(key) is not None for key in ("min_area_px2", "min_visible")),
            f"Điền road.min_area_px2 và road.min_visible. {hint}")
    try:
        ref_width, ref_height = map(number, cfg["ref_resolution"])
        area, visible = number(road["min_area_px2"]), number(road["min_visible"])
        apply_to = cfg["min_visible"]["apply_to"]
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError(f"Cần độ phân giải, hai ngưỡng dạng số và danh sách lớp áp dụng. {hint}") from error
    require(ref_width > 0 and ref_height > 0 and area >= 0 and 0 <= visible <= 1
            and isinstance(apply_to, list) and all(name in ROAD for name in apply_to)
            and cfg.get("overlap_review") in ("off", "review"), f"Cấu hình lọc không hợp lệ. {hint}")
    return cfg


def threshold(cfg, width, height):
    rw, rh = cfg["ref_resolution"]
    return number(cfg["road"]["min_area_px2"]) * width * height / (number(rw) * number(rh))


def reason(category, box, vis, image, cfg):
    if box is None:
        return "empty"
    if box[2] * box[3] < threshold(cfg, image["width"], image["height"]):
        return "area"
    if category in cfg["min_visible"]["apply_to"] and vis < number(cfg["road"]["min_visible"]):
        return "visible"
    return "after"


def read_mask(path):
    with Image.open(path) as image:
        require(image.format == "PNG" and image.mode in ("L", "I", "I;16"),
                f"{path}: cần PNG grayscale số nguyên")
        return np.array(image)


def frames(root):
    rows = read_csv(root / "frames.csv", ["frame_id"])
    ids = [id_token(row["frame_id"]) for row in rows]
    require(ids and len(ids) == len(set(ids)), f"{root}: thiếu hoặc trùng frame_id")
    return sorted(ids)


def export_pilot(root, config, classes, dest, log):
    cfg = filter_config(config)
    mapping = load_yaml(classes)
    names = {raw: name for name in ROAD for raw in mapping["road"][name]}
    objects = defaultdict(dict)
    ids = frames(root)
    for row in read_csv(root / "objects.csv", ["frame_id", "instance_id", "class", "projected_pixels"]):
        frame, instance = row["frame_id"], int(row["instance_id"])
        require(frame in ids and 1 <= instance <= 65535 and instance not in objects[frame],
                f"ID instance trùng/sai: {frame}/{instance}")
        objects[frame][instance] = row
    coco = {"images": [], "annotations": [], "categories": CATEGORIES}
    counts = {name: Counter() for name in (*ROAD, "ignore")}
    for index, frame in enumerate(ids, 1):
        with Image.open(root / "rgb" / f"{frame}.png") as rgb:
            width, height = rgb.size
        mask = read_mask(root / "instance" / f"{frame}.png")
        require(mask.shape == (height, width), f"{frame}: kích thước mask và RGB khác nhau")
        require(set(np.unique(mask)) - {0} <= objects[frame].keys(),
                f"{frame}: instance chưa có metadata")
        image = {"id": index, "file_name": f"{frame}.png", "width": width, "height": height}
        coco["images"].append(image)
        print(f"{frame}: ngưỡng diện tích {threshold(cfg, width, height):.2f} px²")
        for instance, row in sorted(objects[frame].items()):
            raw = row["class"].lower()
            require(raw in names or raw in mapping["ignore"], f"Lớp nguồn không rõ: {raw}")
            name = names.get(raw, "ignore")
            counter = counts[name]
            counter["before"] += 1
            if name == "ignore":
                counter["ignored"] += 1
                continue
            pixels = mask == instance
            box = coco_xywh(box_from_mask(pixels))
            try:
                vis = visibility(pixels.sum(), row["projected_pixels"])
                if box:
                    box = clip_box(box, width, height)
            except ValueError:
                counter["invalid"] += 1
                continue
            flag = reason(name, box, vis, image, cfg)
            counter[flag] += 1
            if flag == "after":
                coco["annotations"].append({
                    "id": len(coco["annotations"]) + 1, "image_id": index,
                    "category_id": ROAD.index(name) + 1, "instance_id": instance,
                    "bbox": box, "area": box[2] * box[3], "iscrowd": 0, "visible": vis,
                })
    fields = ("before", "after", "area", "visible", "empty", "invalid", "ignored")
    write_csv(log, ("class", *fields), [
        {"class": name, **{field: counter[field] for field in fields}}
        for name, counter in counts.items()
    ])
    write_json(dest, coco)
    print(f'S-02 pilot: {sum(c["before"] for c in counts.values())} → {len(coco["annotations"])}')
    return coco


def load_coco(path, *, pilot=None):
    data = load_json(path)
    require({c["id"]: c["name"] for c in data["categories"]} ==
            {c["id"]: c["name"] for c in CATEGORIES} and len(data["categories"]) == len(ROAD),
            f"{path}: taxonomy COCO sai")
    images = {}
    filenames = set()
    for row in data["images"]:
        filename = row["file_name"]
        require(row["id"] not in images and isinstance(row["id"], int)
                and filename not in filenames and filename.endswith(".png")
                and "/" not in filename and "\\" not in filename and ":" not in filename
                and all(type(row[key]) is int and row[key] > 0 for key in ("width", "height")),
                f"{path}: ảnh COCO sai hoặc trùng")
        images[row["id"]] = row
        filenames.add(filename)
    require(images, f"{path}: không có ảnh")
    seen = set()
    for row in data["annotations"]:
        require(type(row["id"]) is int and row["id"] not in seen and row["image_id"] in images
                and row["category_id"] in (1, 2, 3), f"{path}: id annotation sai hoặc trùng")
        seen.add(row["id"])
        image = images[row["image_id"]]
        box = clip_box(row["bbox"], image["width"], image["height"])
        require(box == row["bbox"]
                and number(row["area"]) == box[2] * box[3] and row["iscrowd"] == 0,
                f"{path}: annotation COCO vượt biên hoặc metadata sai")
        has_visibility = "visible" in row
        require((pilot is None or has_visibility == pilot)
                and (not has_visibility or 0 <= number(row["visible"]) <= 1),
                f"{path}: trường visibility của COCO sai")
    return data


def load_filter_data(source, coco):
    path = source.with_name(FILTER_DATA)
    message = f"{path}: dữ liệu lọc không khớp nhãn v1. Chạy python -m simkit data để kiểm tra pack."
    try:
        values = json.loads(zlib.decompress(path.read_bytes()))
    except (zlib.error, ValueError) as error:
        raise ValueError(message) from error
    require(isinstance(values, dict) and values.keys() == {str(row["id"]) for row in coco["annotations"]}
            and all(type(value) in (int, float) and 0 <= value <= 1 for value in values.values()), message)
    return values


def load_filter_source(source):
    coco = load_coco(source, pilot=False)
    values = load_filter_data(source, coco)
    for row in coco["annotations"]:
        row["visible"] = values[str(row["id"])]
    return coco


def overlap(a, b):
    return min(a[0] + a[2], b[0] + b[2]) > max(a[0], b[0]) and (
        min(a[1] + a[3], b[1] + b[3]) > max(a[1], b[1])
    )


def export_v2(source, config, dest, log=None):
    cfg = filter_config(config)
    coco = load_filter_source(source)
    images = {row["id"]: row for row in coco["images"]}
    by_image = defaultdict(list)
    for row in coco["annotations"]:
        by_image[row["image_id"]].append(row)
    kept, audit = [], []
    for row in coco["annotations"]:
        category = ROAD[row["category_id"] - 1]
        frame = images[row["image_id"]]
        vis = row["visible"]
        decision = reason(category, row["bbox"], vis, frame, cfg)
        review = (cfg["overlap_review"] == "review" and not vis and
                  any(other["category_id"] != row["category_id"] and overlap(row["bbox"], other["bbox"])
                      for other in by_image[row["image_id"]]))
        if decision == "after":
            kept.append({key: value for key, value in row.items() if key != "visible"})
        if review or decision != "after":
            audit.append({"file_name": frame["file_name"], "id": row["id"],
                          "decision": decision, "overlap_review": "yes" if review else "no"})
    if log:
        write_csv(log, ["file_name", "id", "decision", "overlap_review"], audit)
    coco["annotations"] = kept
    write_json(dest, coco)
    return coco
