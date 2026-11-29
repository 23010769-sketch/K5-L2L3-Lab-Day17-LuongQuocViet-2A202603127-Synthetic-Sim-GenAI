"""T6 image import, provenance and review validation."""
import hashlib
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from PIL import Image

from . import cvat
from .io import load_json, load_yaml, read_csv, require, safe_file, write_csv
from .labels import ROAD

MODEL = "stable-diffusion-v1-5/stable-diffusion-v1-5"
REVISION = "451f4fe16113bff5a5d2269ed5ad43b0592e9a14"
PROMPT_ID = "P-S03-01"
PROMPT = ("special_case", "scene", "time_weather", "camera", "objects_counts", "style")
CHECKLIST = ("count", "wheels_limbs", "sign_text", "shadows", "lane_marks")
REVIEW = ("file", *CHECKLIST, "decision", "reason")
LABELS = "genai/boxes.xml"
GENERATED = "genai/generated"
FALLBACK = "genai/fallback"
OBSERVATION = "genai/observation.md"
ROUTE_HELP = ('Chạy "python -m simkit genai-import <tệp.zip>" để nhập ZIP từ Colab '
              'hoặc "python -m simkit route T6 fallback" để dùng ảnh dự phòng.')


def check_prompt(root):
    card = load_yaml(root / "genai/prompts.yaml")
    require(isinstance(card, dict) and card.get("id") == PROMPT_ID
            and all(isinstance(card.get(key), str) and card[key].strip() for key in (*PROMPT, "negative")),
            "Điền đủ sáu phần của prompt P-S03-01 và negative trong genai/prompts.yaml theo T6.")
    return ", ".join(card[key].strip() for key in PROMPT), card["negative"].strip()


def image_set(folder, count, *, fixture=False):
    rows = load_json(folder / "provenance.json")
    require(isinstance(rows, list) and len(rows) == count, f"Cần {count} dòng provenance")
    records = {}
    for row in rows:
        name = row["file"]
        require(re.fullmatch(r"[A-Za-z0-9_-]+\.png", name) and name not in records,
                f"Tên PNG sai hoặc trùng: {name}")
        require(row["prompt_id"] == PROMPT_ID and all(isinstance(row.get(key), str) and row[key].strip()
                for key in ("prompt", "negative", "model_revision"))
                and type(row["gen_seed"]) is int and 0 <= row["gen_seed"] < 2**32
                and type(row["steps"]) is int and row["steps"] > 0,
                f"{name}: provenance thiếu hoặc sai")
        require((row["model"], row["rights_ref"]) == (("procedural_fixture", "F0") if fixture else
                (MODEL, "SD15")) and (fixture or re.fullmatch(r"[a-f0-9]{40}", row["model_revision"])),
                f"{name}: provenance model không hợp lệ")
        path = safe_file(folder / "rgb", name)
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        require(row["sha256"] == digest, f"{name}: SHA256 không khớp")
        with Image.open(path) as image:
            require(image.format == "PNG" and image.mode == "RGB", f"{name}: cần ảnh PNG RGB")
            size = image.size
            image.verify()
        require(row["size"] == list(size), f"{name}: kích thước trong provenance không khớp")
        records[name] = row
    require({p.name for p in (folder / "rgb").iterdir()} - {".DS_Store"} == records.keys(),
            "Tập tệp PNG không khớp provenance")
    return records


def generated_set(folder, root):
    records = image_set(folder, 4)
    prompt, negative = check_prompt(root)
    require(all(row["model_revision"] == REVISION and (row["prompt"], row["negative"]) == (prompt, negative)
                for row in records.values()), "Prompt hoặc revision trong ZIP không khớp")
    require(len({row["gen_seed"] for row in records.values()}) == 4, "Cần bốn seed khác nhau")
    return records


def import_zip(root, archive):
    dest = root / GENERATED
    dest.parent.mkdir(parents=True, exist_ok=True)
    review = root / "genai/review.csv"
    existing = read_csv(review, REVIEW) if review.exists() else []
    with TemporaryDirectory(prefix=".t6-", dir=dest.parent) as work:
        stage = Path(work)
        with ZipFile(archive) as zf:
            entries = zf.infolist()
            require(len(entries) == 5 and len({entry.filename for entry in entries}) == 5
                    and "provenance.json" in zf.namelist()
                    and all(entry.file_size <= 4 * 1024 * 1024 and (
                        entry.filename == "provenance.json"
                        or re.fullmatch(r"rgb/[A-Za-z0-9_-]+\.png", entry.filename)) for entry in entries),
                    "ZIP cần provenance.json và bốn tệp rgb/*.png. Dùng ZIP tải từ ô cuối của notebook Colab.")
            (stage / "rgb").mkdir()
            for entry in entries:
                (stage / entry.filename).write_bytes(zf.read(entry))
        records = generated_set(stage, root)
        if dest.exists():
            require(generated_set(dest, root) == records, f"Đã có lượt sinh khác tại {dest}")
        else:
            stage.rename(dest)
    if not existing:
        write_csv(review, REVIEW, [{"file": name} for name in records])


def source(root, pack):
    path = root / "route.yaml"
    routes = load_yaml(path) if path.exists() else {}
    route = routes.get("T6") if isinstance(routes, dict) else None
    require(route in ("colab", "fallback"), f"Chưa chọn tuyến T6 hợp lệ. {ROUTE_HELP}")
    if route == "colab":
        folder = root / GENERATED
        return folder, generated_set(folder, root), route
    folder = pack / FALLBACK
    return folder, image_set(folder, 8, fixture=load_yaml(pack / "pack.yaml")["kind"] == "fixture"), route


def reviews(root, records, route):
    rows = read_csv(root / "genai/review.csv", REVIEW)
    names = {row["file"] for row in rows}
    require(len(rows) == len(names) == 4 and names <= records.keys(),
            "Điền tên bốn ảnh khác nhau (tệp PNG) từ tuyến T6 đã chọn vào genai/review.csv.")
    for row in rows:
        require(all(row[k] in ("đạt", "lỗi", "không áp dụng") for k in CHECKLIST)
                and row["decision"] in ("keep", "inpaint", "reject") and row["reason"].strip(),
                f"Điền đủ checklist, decision và reason cho {row['file']} trong genai/review.csv theo T6.")
    kept = sum(row["decision"] == "keep" for row in rows)
    require(kept <= 2 and (route == "colab" or kept == 2),
            "Chọn tối đa hai ảnh keep khi tự sinh, đúng hai ảnh keep khi dùng ảnh dự phòng")
    return rows


def label_spec(folder, records, rows):
    names = sorted(row["file"] for row in rows if row["decision"] == "keep")
    images = {name: tuple(records[name]["size"]) for name in names}
    hashes = "".join(records[name]["sha256"] for name in names)
    title = "Day17-S03-" + hashlib.sha256(hashes.encode("ascii")).hexdigest()[:16]
    return folder, title, images, ROAD


def checked_boxes(path, spec):
    _, title, images, classes = spec
    boxes = cvat.parse_xml(path, title, images, classes)
    require(all(boxes.values()), "Cần ít nhất một box trên mỗi ảnh keep")
    return boxes


def check_labels(root, spec):
    path = root / LABELS
    if spec[2] or path.exists():
        return checked_boxes(path, spec)
    return {}


def check_observation(details, rows, records):
    name = details["Ảnh"]
    require(name in {row["file"] for row in rows}, "Quan sát cần dùng một ảnh đã review")
    row = records[name]
    require(details["Seed"].strip() == str(row["gen_seed"])
            and details["Prompt"].strip() == row["prompt"]
            and details["Negative"].strip() == row["negative"], "Seed hoặc prompt quan sát không khớp provenance")
