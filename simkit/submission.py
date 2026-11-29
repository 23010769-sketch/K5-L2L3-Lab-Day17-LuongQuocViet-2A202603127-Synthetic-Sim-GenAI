import re
from collections import Counter

from . import genai
from .cvat import TASKS, parse_xml, task_spec
from .io import load_yaml, read_csv, read_text, require, write_csv, write_text
from .labels import filter_config, load_coco
from .packs import check_card
from .qc import records

EVIDENCE = {
    "submission/T1_when_synthetic.md": ("Ca 1", "Ca 2", "Ca 3", "Ca 4"),
    "submission/T3_param_check.md": ("Tham số", "Sự kiện", "Fallback"),
    "submission/T4_predict.md": ("Box 1", "Box 2", "Box 3", "Visible 1", "Visible 2"),
    "kitti_check/T4b_answers.md": ("Stem", "Intensity", "Điểm chiếu", "Hướng"),
    genai.OBSERVATION: ("Ảnh", "Seed", "Prompt", "Negative", "Quan sát"),
    "qc/rootcause.md": ("Mẫu lỗi", "Nguyên nhân", "Luật"),
}
EVIDENCE_HINTS = {
    "submission/T1_when_synthetic.md": (
        "Mỗi ca ghi lựa chọn, dấu `|` rồi một câu giải thích. Xem bốn tình huống ở T1 trong GUIDE.md."
    ),
    "submission/T3_param_check.md": (
        "Ghi sai lệch không dùng giá trị dự phòng ở dòng Tham số. Ghi trường đã dùng giá trị dự phòng ở dòng Fallback."
    ),
    "submission/T4_predict.md": "Mỗi dòng Box ghi `x y w h`. Mỗi dòng Visible ghi tỷ lệ pixel nhìn thấy.",
    "kitti_check/T4b_answers.md": (
        "Stem là tên tệp bỏ phần đuôi. Tra `dropped`, `intensity` và `marker` "
        "trong `out/kitti/report.json` cho ba câu đầu."
    ),
    genai.OBSERVATION: (
        "Chọn một ảnh đã rà. Chép Seed, Prompt và Negative từ provenance của ảnh đó. Ghi một chi tiết thấy trong ảnh."
    ),
    "qc/rootcause.md": "Ghi tên ảnh có lỗi và mô tả ngắn lỗi nhìn thấy. Nêu nguyên nhân và tên trường YAML đã sửa.",
}
ROUTES = {"T3": {"cached", "offline"}, "T5": {"cvat", "offline"},
          "T6": {"colab", "fallback"}}
SECTIONS = ("card", "labels", "cvat", "genai", "qc")


def evidence(root, path):
    text = read_text(root / path)
    require("TODO(học viên)" not in text, f"{path}: còn TODO. Điền câu trả lời theo GUIDE.md.")
    pairs = re.findall(r"^- ([^\n]+?):[ \t]*([^\n]+)$", text, re.MULTILINE)
    found = dict(pairs)
    require(len(pairs) == len(found), f"{path}: lặp dòng bằng chứng. Giữ một dòng cho mỗi trường.")
    require(set(EVIDENCE[path]) <= found.keys() and all(found[k].strip() for k in EVIDENCE[path]),
            f"{path}: thiếu dòng bằng chứng. Điền đủ các trường theo GUIDE.md.")
    return found


def blank_evidence(path):
    return EVIDENCE_HINTS[path] + "\n\n" + "".join(f"- {field}: TODO(học viên)\n" for field in EVIDENCE[path])


def templates(root):
    for path in EVIDENCE:
        if not (root / path).exists():
            write_text(root / path, blank_evidence(path))
    review = root / "genai/review.csv"
    if not review.exists():
        write_csv(review, genai.REVIEW, [])


def check_xml(root, pack, name):
    folder, title, images, classes = task_spec(pack, name)
    boxes = parse_xml(root / TASKS[name][1], title, images, classes)
    prelabels = parse_xml(folder / "prelabels.xml", title, images, classes)
    if boxes == prelabels:
        print(f"CẢNH BÁO: {name} có vẻ chưa sửa nhãn")
    for frame, submitted in boxes.items():
        known = {b["attributes"]["pid"] for b in prelabels[frame] if "pid" in b["attributes"]}
        require(all(not b["attributes"].get("pid") or b["attributes"]["pid"] in known for b in submitted),
                f"{frame}: pid không thuộc pre-label của frame")
    return boxes


def check_section(root, pack, section):
    if section == "card":
        check_card(root)
        for path in ("submission/T1_when_synthetic.md", "submission/T3_param_check.md"):
            evidence(root, path)
    elif section == "labels":
        filter_config(root / "configs/filter.yaml")
        coco = load_coco(root / "labels/S-02_pilot_coco.json", pilot=True)
        counts = read_csv(root / "labels/filter_log.csv", ("class", "before", "after", "area", "visible",
                                                        "empty", "invalid", "ignored"))
        require(Counter(r["class"] for r in counts) == Counter(("person", "car", "bus", "ignore")),
                "filter_log.csv thiếu lớp")
        reasons = ("after", "area", "visible", "empty", "invalid", "ignored")
        require(all(int(r["before"]) == sum(int(r[k]) for k in reasons)
                    and all(int(r[k]) >= 0 for k in reasons) for r in counts), "filter_log.csv sai tổng")
        grouped = Counter(r["category_id"] for r in coco["annotations"])
        require(all(int(r["after"]) == grouped.get({"person": 1, "car": 2, "bus": 3}.get(r["class"]), 0)
                    for r in counts), "filter_log.csv không khớp COCO")
        for path in ("submission/T4_predict.md", "kitti_check/T4b_answers.md"):
            evidence(root, path)
    elif section == "cvat":
        check_xml(root, pack, "road")
    elif section == "genai":
        folder, sources, route = genai.source(root, pack)
        genai.check_prompt(root)
        rows = genai.reviews(root, sources, route)
        genai.check_labels(root, genai.label_spec(folder, sources, rows))
        genai.check_observation(evidence(root, genai.OBSERVATION), rows, sources)
    elif section == "qc":
        if records(root, pack)["v1"]["verdict"] == "Hold":
            evidence(root, "qc/rootcause.md")


def check_routes(root):
    path = root / "route.yaml"
    routes = load_yaml(path) if path.exists() else {}
    require(isinstance(routes, dict), "route.yaml sai định dạng. Giữ mỗi tuyến trên một dòng, ví dụ T3: cached.")
    help_by_task = {
        "T3": 'Chạy "python -m simkit compare-card --route cached".',
        "T5": 'Chạy "python -m simkit normalize road <tệp.xml hoặc tệp.zip>".',
        "T6": genai.ROUTE_HELP,
    }
    for task, allowed in ROUTES.items():
        require(routes.get(task) in tuple(allowed), f"route.yaml thiếu hoặc sai tuyến {task}. {help_by_task[task]}")
    require(routes.keys() == ROUTES.keys(), "Trong route.yaml chỉ giữ ba tuyến T3, T5 và T6.")
