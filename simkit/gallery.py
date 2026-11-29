import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image

from . import genai
from .cvat import parse_xml, task_spec
from .io import read_csv, read_text, require, safe_file, write_text
from .labels import ROAD, frames, read_mask
from .qc import ERRORS, SAMPLE, inputs, sample_path


def preview(pack, output):
    run = pack / "sim/pilot"
    output.mkdir(parents=True, exist_ok=True)
    for frame in frames(run)[:5]:
        with Image.open(run / "rgb" / f"{frame}.png") as image:
            rgb = np.array(image.convert("RGB"))
        mask = read_mask(run / "instance" / f"{frame}.png")
        for instance in np.unique(mask):
            if not instance:
                continue
            selection = mask == instance
            color = np.array([(int(instance) * k) % 256 for k in (89, 151, 211)])
            rgb[selection] = (rgb[selection] * 0.55 + color * 0.45).astype(np.uint8)
        Image.fromarray(rgb).save(output / f"{frame}.png")
    print(f"Đã tạo preview → {output}")


def gallery(root, pack, task, version, resume=None):
    out = root / "out" / f"gallery_{task}.html"
    groups = {}
    if task == "qc":
        _, _, coco, expected = inputs(root, pack, version)
        sample = sample_path(root, version)
        rows = read_csv(sample, SAMPLE)
        require([(row["frame"], row["group"]) for row in rows] == expected,
                f"{sample}: danh sách mẫu sai, xem bước QC trong GUIDE.md")
        groups = dict(expected)
        folder = pack / "road/qc"
        sizes = {row["file_name"]: (row["width"], row["height"]) for row in coco["images"]}
        images = {name: sizes[name] for name in groups}
        by_id = {row["id"]: row["file_name"] for row in coco["images"]}
        found = {name: [] for name in images}
        for row in coco["annotations"]:
            name = by_id[row["image_id"]]
            if name in found:
                x, y, w, h = row["bbox"]
                found[name].append({"label": ROAD[row["category_id"] - 1], "bounds": [x, y, x+w, y+h],
                                    "occluded": "0", "attributes": {}})
        title, classes = f"QC {version}", ROAD
    elif task == "genai":
        folder, records, route = genai.source(root, pack)
        rows = genai.reviews(root, records, route)
        folder, title, images, classes = genai.label_spec(folder, records, rows)
        require(images, "Không có ảnh keep để gắn box. Bỏ qua XML và điền genai/observation.md theo T6.")
        found = parse_xml(resume, title, images, classes) if resume else {name: [] for name in images}
    else:
        folder, title, images, classes = task_spec(pack, task, check_images=True)
        found = parse_xml(resume or folder / "prelabels.xml", title, images, classes)
    config = {"title": title, "classes": classes, "task": task, "images": [
        {"name": name, "group": groups.get(name, ""), "width": w, "height": h, "boxes": found[name],
         "src": safe_file(folder / "rgb", name).resolve().as_uri()}
        for name, (w, h) in images.items()
    ]}
    if task == "qc":
        config["qc"] = {"rows": rows, "errors": ERRORS, "fields": SAMPLE, "filename": sample.name}
    serialized = json.dumps(config, ensure_ascii=False)
    # A regenerated gallery can reuse drafts only for the same inputs.
    config["draft"] = hashlib.sha256(serialized.encode("utf-8")).hexdigest()
    template = read_text(Path(__file__).with_name("editor.html"))
    write_text(out, template.replace("__DATA__", json.dumps(config, ensure_ascii=False).replace("<", "\\u003c")))
    print(f"Mở trong trình duyệt: {out}")
