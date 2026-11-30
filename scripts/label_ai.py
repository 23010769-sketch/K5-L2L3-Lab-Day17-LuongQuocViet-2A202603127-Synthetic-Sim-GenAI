"""Mở trình gán nhãn cho mọi ảnh trong ai_images/. Chạy lại với --resume để sửa tiếp."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import parse_xml  # noqa: E402
from simkit.labels import ROAD  # noqa: E402

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--resume", type=Path, help="XML đã tải trước đó")
args = parser.parse_args()

sizes = {}
for path in sorted((ROOT / "ai_images").iterdir()):
    if path.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
        with Image.open(path) as image:
            sizes[path.name] = image.size
if not sizes:
    sys.exit("Chưa có ảnh nào trong ai_images/")

title = "Day17-ai-images"
found = parse_xml(args.resume, title, sizes, ROAD) if args.resume else {name: [] for name in sizes}
config = {"title": title, "classes": ROAD, "task": "genai", "images": [
    {"name": name, "group": "", "width": w, "height": h, "boxes": found[name],
     "src": (ROOT / "ai_images" / name).as_uri()}
    for name, (w, h) in sizes.items()
]}
config["draft"] = hashlib.sha256(json.dumps(config).encode()).hexdigest()
template = (ROOT / "simkit/editor.html").read_text(encoding="utf-8")
out = ROOT / "out/label_ai.html"
out.parent.mkdir(exist_ok=True)
out.write_text(template.replace("__DATA__", json.dumps(config).replace("<", "\\u003c")), encoding="utf-8")
print(f"{len(sizes)} ảnh. Mở trong trình duyệt: {out}")
