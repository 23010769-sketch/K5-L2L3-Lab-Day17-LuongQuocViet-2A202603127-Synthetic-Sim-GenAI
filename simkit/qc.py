import csv
from datetime import date
from random import Random

from .io import number, read_csv, require, sha1, write_csv
from .labels import load_coco

SAMPLE = ("frame", "group", "checked", "error_type", "critical", "note")
ERRORS = ("none", "box_khong_co_vat", "sai_lop", "box_long", "thieu_box", "khac")
DECISION = ("product_id", "version", "label_file", "label_sha1", "N", "n", "errors", "rate",
            "audit_n", "audit_errors", "critical", "verdict", "sample_file", "sample_sha1", "date")


def paths(root, pack, version):
    return {
        "v1": ("S-01G", pack / "road/qc/v1.json"),
        "v2": ("S-01G", root / "labels/S-01G_v2.json"),
    }[version]


def sample_path(root, version):
    return root / "qc" / f"sample_{version}.csv"


def selected(coco, version, v1=()):
    names = {row["file_name"] for row in coco["images"]}
    count = min(len(names), max(30, len(names) // 10))
    old = {row["frame"] for row in v1}
    require(old <= names and len(old) == len(v1), "Frame v1 sai hoặc trùng")
    eligible = sorted(names - old)
    fresh = sorted(Random(7).sample(eligible, min(count, len(eligible))))
    audit = sorted(row["frame"] for row in v1 if row["error_type"] != "none")
    return [(name, "fresh") for name in fresh] + [(name, "audit") for name in audit]


def checked_rows(path, expected):
    rows = read_csv(path, SAMPLE)
    version = path.stem.removeprefix("sample_")
    require([(r["frame"], r["group"]) for r in rows] == expected,
            f"{path}: danh sách mẫu sai. Kiểm tra đã lưu đúng CSV {version} theo CP4 trong GUIDE.md.")
    for row in rows:
        kind = row["error_type"]
        require(row["checked"] == "yes" and kind in ERRORS and row["critical"] in ("yes", "no")
                and (kind == "none" or row["note"].strip())
                and not (kind == "none" and row["critical"] == "yes"),
                f"{path}: chưa rà hoặc điền sai {row['frame']}. "
                f'Chạy "python -m simkit gallery qc --version {version}", rà đủ ảnh rồi tải CSV vào qc/{path.name}.')
    return rows


def inputs(root, pack, version):
    item, labels = paths(root, pack, version)
    coco = load_coco(labels, pilot=False)
    prior = []
    if version == "v2":
        v1 = load_coco(paths(root, pack, "v1")[1], pilot=False)
        require(coco["images"] == v1["images"], "v2 phải giữ nguyên tập ảnh")
        prior = checked_rows(sample_path(root, "v1"), selected(v1, "v1"))
    return item, labels, coco, selected(coco, version, prior)


def draw(root, pack, version):
    _, _, _, expected = inputs(root, pack, version)
    path = sample_path(root, version)
    if path.exists():
        old = read_csv(path, SAMPLE)
        require([(r["frame"], r["group"]) for r in old] == expected,
                f"{path}: mẫu cũ khác mẫu mới. Chuyển tệp cũ sang tên khác rồi chạy lại qc {version}.")
    else:
        write_csv(path, SAMPLE, [dict(zip(SAMPLE, (name, group, "", "", "no", "")))
                                 for name, group in expected])
    print(f"Đã lấy mẫu {version}: {len(expected)} dòng")


def verdict(rows):
    fresh = [r for r in rows if r["group"] == "fresh"]
    audit = [r for r in rows if r["group"] == "audit"]
    require(fresh, "Thiếu mẫu fresh")
    errors = sum(r["error_type"] != "none" for r in fresh)
    audit_errors = sum(r["error_type"] != "none" for r in audit)
    critical = sum(r["critical"] == "yes" for r in rows)
    return {"n": len(fresh), "errors": errors, "rate": f"{errors / len(fresh):.8f}",
            "audit_n": len(audit), "audit_errors": audit_errors, "critical": critical,
            "verdict": "Release" if errors * 20 <= len(fresh) and not critical and not audit_errors else "Hold"}


def label_record(root, pack, version):
    item, labels, coco, expected = inputs(root, pack, version)
    sample = sample_path(root, version)
    rows = checked_rows(sample, expected)
    name = "pack/road/qc/v1.json" if version == "v1" else labels.relative_to(root).as_posix()
    return {"product_id": item, "version": version, "label_file": name,
            "label_sha1": sha1(labels, normalize_newlines=True), "N": str(len(coco["images"])),
            **{key: str(value) for key, value in verdict(rows).items()},
            "sample_file": sample.relative_to(root).as_posix(), "sample_sha1": sha1(sample, normalize_newlines=True)}


def record(root, pack, version):
    result = label_record(root, pack, version)
    result["date"] = date.today().isoformat()
    path = root / "qc/decisions.csv"
    rows = read_csv(path, DECISION) if path.is_file() else []
    rows = [row for row in rows if row["version"] != version] + [result]
    for file in ("decisions.csv", "release.csv"):
        write_csv(root / "qc" / file, DECISION, [{key: row[key] for key in DECISION} for row in rows])
    print(f"{result['verdict'].upper()} — {result['errors']}/{result['n']} fresh, "
          f"{result['audit_errors']}/{result['audit_n']} audit, {result['critical']} critical")
    return result


def validate_record(root, pack, row):
    version = row["version"]
    date.fromisoformat(row["date"])
    require(all((number(row[key]) == number(value) if key == "rate" else row[key] == value)
                for key, value in label_record(root, pack, version).items()),
            f"Bản ghi QC {version} không khớp nhãn, mẫu hoặc phán quyết. "
            f'Kiểm tra đúng phiên bản nhãn và CSV đã rà rồi chạy lại "python -m simkit verdict {version}".')


def require_v1_verdict(root, pack):
    message = 'Hoàn tất rà mẫu v1 rồi chạy "python -m simkit verdict v1" trước khi xuất nhãn v2.'
    try:
        rows = [row for row in read_csv(root / "qc/decisions.csv", DECISION) if row["version"] == "v1"]
        require(len(rows) == 1, "Cần đúng một bản ghi QC v1")
        validate_record(root, pack, rows[0])
    except (OSError, ValueError, TypeError, KeyError, csv.Error) as error:
        raise ValueError(message) from error


def records(root, pack):
    rows = read_csv(root / "qc/decisions.csv", DECISION)
    require(rows == read_csv(root / "qc/release.csv", DECISION),
            "decisions.csv và release.csv không khớp. Chạy lại verdict cho phiên bản đã rà theo CP4.")
    versions = {}
    for row in rows:
        version = row["version"]
        require(version in ("v1", "v2") and version not in versions, "Phiên bản QC sai hoặc trùng")
        validate_record(root, pack, row)
        versions[version] = row
    require("v1" in versions, 'Thiếu quyết định v1. Rà mẫu rồi chạy "python -m simkit verdict v1".')
    require(versions["v1"]["verdict"] != "Hold" or "v2" in versions,
            'Thiếu quyết định v2 sau Hold. Xuất nhãn, rà mẫu v2 rồi chạy "python -m simkit verdict v2" theo CP4.')
    return versions
