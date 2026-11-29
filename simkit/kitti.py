"""KITTI velodyne is x forward/y left/z up. Camera is x right/y down/z forward."""
import math
import shutil

import numpy as np
from PIL import Image, ImageDraw

from .io import id_token, load_json, number, read_csv, require, write_json, write_text
from .labels import clip_box
from .packs import matrix

TYPES = {"person": "Pedestrian", "car": "Car", "bus": "DontCare", "ignore": "DontCare"}


def project(point, tr, proj):
    pixel = proj @ np.r_[tr @ np.r_[point, 1], 1]
    require(pixel[2] > 0, "Điểm mốc ở sau camera")
    return (pixel[:2] / pixel[2]).tolist()


def rotation_y(heading_camera):
    x, _, z = map(number, heading_camera)
    require(x or z, "Thiếu hướng nằm ngang")
    yaw = math.atan2(-z, x)
    return (yaw + math.pi) % (2 * math.pi) - math.pi


def serialize_label(row, width, height):
    x, y, w, h = clip_box(row["bbox"], width, height)
    kind = TYPES[row["class"]]
    if kind == "DontCare":
        return f"DontCare -1 -1 -10 {x:g} {y:g} {x + w:g} {y + h:g} -1 -1 -1 -1000 -1000 -1000 -10"
    size = list(map(number, row["dimensions_hwl"]))
    loc = list(map(number, row["bottom_center_camera"]))
    require(len(size) == len(loc) == 3 and min(size) > 0 and loc[2] > 0, "Hộp 3D sai")
    yaw = rotation_y(row["heading_camera"])
    alpha = (yaw - math.atan2(loc[0], loc[2]) + math.pi) % (2 * math.pi) - math.pi
    trunc = number(row["truncated"])
    occ = row["occluded"]
    require(0 <= trunc <= 1 and type(occ) is int and 0 <= occ <= 3, "Thuộc tính KITTI sai")
    values = [trunc, occ, alpha, x, y, x + w, y + h, *size, *loc, yaw]
    return kind + " " + " ".join(f"{v:.8g}" for v in values)


def inventory(root):
    rows = read_csv(root / "frames.csv", ["stem", "rgb_frame", "lidar_frame", "meta_frame"])
    stems = [id_token(row["stem"]) for row in rows]
    require(len(stems) == len(set(stems)), "Trùng KITTI stem")
    for row in rows:
        frame = id_token(row["rgb_frame"])
        paths = {
            "rgb": root / "rgb" / f"{frame}.png",
            "lidar": root / "lidar" / f'{id_token(row["lidar_frame"])}.bin',
            "meta": root / "meta" / f'{id_token(row["meta_frame"])}.json',
        }
        missing = [name for name, path in paths.items() if not path.is_file()]
        aligned = len({row["rgb_frame"], row["lidar_frame"], row["meta_frame"]}) == 1
        yield row, paths, missing, aligned and not missing


def export_kitti(root, out):
    kept, dropped, limits = [], [], []
    projection = None
    mark = load_json(root / "marker.json")
    for row, paths, missing, valid in inventory(root):
        stem, frame = row["stem"], row["rgb_frame"]
        if not valid:
            dropped.append({"stem": stem, "missing": missing, "ids": row})
            continue
        meta = load_json(paths["meta"])
        require(meta["frame_id"] == frame, "Frame metadata lệch")
        tr = matrix(meta["Tr_velo_to_cam"], (3, 4))
        rect = matrix(meta["R0_rect"], (3, 3))
        proj = matrix(meta["P2"], (3, 4))
        require(paths["lidar"].stat().st_size % 16 == 0, "LiDAR cần float32 xyzi")
        xyzi = np.fromfile(paths["lidar"], dtype="<f4").reshape((-1, 4))
        require(xyzi.size and np.isfinite(xyzi).all(), "LiDAR rỗng hoặc có giá trị vô hạn")
        limits.extend([float(xyzi[:, 3].min()), float(xyzi[:, 3].max())])
        with Image.open(paths["rgb"]) as image:
            width, height = image.size
        files = {"image_2": (paths["rgb"], ".png"), "velodyne": (paths["lidar"], ".bin")}
        semantic = root / "semantic_lidar" / f"{frame}.bin"
        if semantic.is_file():
            require(semantic.stat().st_size % 24 == 0, "Semantic LiDAR cần record 24 byte")
            files["semantic"] = (semantic, ".bin")
        for folder, (source, suffix) in files.items():
            dest = out / folder / (stem + suffix)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, dest)
        for folder in ("label_2", "calib"):
            path = out / folder / f"{stem}.txt"
            if folder == "label_2":
                lines = [serialize_label(obj, width, height) for obj in meta["objects"]]
            else:
                lines = [key + ": " + " ".join(f"{v:.12g}" for v in matrix_.flat)
                         for key, matrix_ in (("P2", proj), ("R0_rect", rect), ("Tr_velo_to_cam", tr))]
            write_text(path, "".join(line + "\n" for line in lines))
        if mark["stem"] == stem:
            index = mark["point_index"]
            require(type(index) is int and 0 <= index < len(xyzi), "Chỉ số điểm mốc sai")
            projection = {"stem": stem, "point_index": index, "xy": project(xyzi[index, :3], rect @ tr, proj)}
            with Image.open(paths["rgb"]) as original:
                overlay = original.convert("RGB")
            x, y = projection["xy"]
            require(0 <= x < width and 0 <= y < height, "Điểm mốc chiếu ngoài ảnh")
            draw = ImageDraw.Draw(overlay)
            draw.line((x-8, y, x+8, y), width=2, fill="#ffdb38")
            draw.line((x, y-8, x, y+8), width=2, fill="#ffdb38")
            overlay.save(out / f"overlay_{stem}.png")
        kept.append(stem)
    require(kept and projection,
            'Thiếu triplet hợp lệ hoặc điểm mốc. Chạy "python -m simkit data" để kiểm tra pack theo CP0.')
    # Remove stale outputs belonging to dropped stems when re-exporting the same fixture.
    for item in dropped:
        for folder, suffix in (("image_2", ".png"), ("velodyne", ".bin"), ("semantic", ".bin"),
                               ("label_2", ".txt"), ("calib", ".txt")):
            (out / folder / (item["stem"] + suffix)).unlink(missing_ok=True)
    report = {"kept": kept, "dropped": dropped, "intensity": [min(limits), max(limits)], "marker": projection}
    write_json(out / "report.json", report)
    print(f"KITTI: {len(kept)} triplet, bỏ {len(dropped)}, intensity={report['intensity']}")
    return report
