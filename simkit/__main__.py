import argparse
import csv
from importlib.metadata import version
from pathlib import Path
import shutil
import sys
import xml.etree.ElementTree as ET
from zipfile import BadZipFile

import yaml

from . import cvat, gallery, genai, kitti, labels, packs, qc, submission
from .io import configure_cli_output, load_yaml, require, write_text

ERRORS = (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError, ET.ParseError,
          BadZipFile, yaml.YAMLError, csv.Error, ArithmeticError, RecursionError)
VERSIONS = ("v1", "v2")
GUIDE_STEP = "Kiểm tra bước trước đó trong GUIDE.md."
PACK_STEP = ('Kiểm tra đang ở gốc repo có data/class_pack/. '
             f'{packs.PACK_RESTORE_HINT} Sau đó chạy "python -m simkit data" theo CP0.')
COLAB_ZIP_STEP = "Tải ZIP từ ô cuối của notebook Colab và truyền đường dẫn tệp vào genai-import."
ROAD_EXPORT_STEP = "Tải XML từ gallery road hoặc xuất ZIP từ CVAT, rồi truyền đường dẫn tệp vào normalize road."
GENAI_EXPORT_STEP = "Tải XML từ gallery genai, rồi truyền đường dẫn tệp vào normalize genai."
RESUME_STEP = "Truyền đường dẫn tới XML đã lưu vào --resume, hoặc bỏ --resume để mở gallery."


def error_message(error, step=GUIDE_STEP, *, pack=None):
    if isinstance(error, BadZipFile):
        return f"Tệp ZIP không đọc được. {step}"
    if not isinstance(error, FileNotFoundError) or not error.filename:
        return str(error)
    path = Path(error.filename)
    relative = path.as_posix()
    if path.name in ("pack.yaml", "SHA1SUMS.csv") or (pack is not None and path.resolve().is_relative_to(pack)):
        step = PACK_STEP
    elif path.name.startswith("sample_") and path.suffix == ".csv":
        version = path.stem.removeprefix("sample_")
        step = f'Chạy "python -m simkit qc {version}" để tạo mẫu.'
    else:
        for suffix, action in {
            "scenarios/S-02.yaml": "Điền phiếu S-02 theo T2 trong GUIDE.md.",
            "configs/capture_car_0231.yaml": "Khôi phục phiếu camera #0231 từ repo của lớp.",
            "configs/classes.yaml": "Khôi phục cấu hình lớp từ repo của lớp.",
            "configs/filter.yaml": "Điền cấu hình lọc theo T4 trong GUIDE.md.",
            "genai/prompts.yaml": "Điền thẻ prompt theo T6 trong GUIDE.md.",
            "genai/review.csv": 'Chạy "python -m simkit templates" rồi điền bảng rà ảnh theo T6.',
            "labels/S-02_pilot_coco.json": 'Chạy "python -m simkit filter" để xuất nhãn.',
            "labels/filter_log.csv": 'Chạy "python -m simkit filter" để xuất bảng đếm.',
            "labels/S-01G_v2.json": 'Chạy "python -m simkit export" để xuất nhãn v2.',
            "qc/decisions.csv": 'Chạy "python -m simkit verdict v1" hoặc "python -m simkit verdict v2" theo CP4.',
            "qc/release.csv": 'Chạy lại "python -m simkit verdict" với phiên bản đã rà để tạo tệp.',
            "cvat/road_fix.xml": ROAD_EXPORT_STEP,
            "genai/boxes.xml": GENAI_EXPORT_STEP,
            "genai/generated/provenance.json": COLAB_ZIP_STEP,
        }.items():
            if relative.endswith("/" + suffix) or relative == suffix:
                step = action
                break
        else:
            if path.suffix == ".md":
                step = 'Chạy "python -m simkit templates" rồi điền theo GUIDE.md.'
    return f"Thiếu tệp {path}. {step}"


def doctor(root, pack):
    if not (pack / "pack.yaml").is_file():
        raise FileNotFoundError(2, "Thiếu pack", str(pack / "pack.yaml"))
    if sys.version_info[:2] != (3, 12):
        print(f"CẢNH BÁO: Python {sys.version.split()[0]}; lớp dùng 3.12.x")
    free = shutil.disk_usage(root).free / 2**30
    if free < 2:
        print("CẢNH BÁO: còn dưới 2 GiB đĩa trống")
    installed = [f"{name} {version(name)}" for name in ("numpy", "Pillow", "PyYAML")]
    print(f"Đạt kiểm tra môi trường · Python {sys.version.split()[0]} · {pack.name} · "
          f"đĩa trống {free:.1f} GiB · {', '.join(installed)}")


def set_route(root, task, route):
    choices = tuple(sorted(submission.ROUTES[task]))
    require(route in choices, genai.ROUTE_HELP if task == "T6"
            else f'Chạy "python -m simkit route {task} {choices[0]}" hoặc dùng tuyến {choices[1]}.')
    path = root / "route.yaml"
    data = load_yaml(path) if path.exists() else None
    data = {} if data is None else data
    require(isinstance(data, dict), "Sửa route.yaml để mỗi tuyến nằm trên một dòng, ví dụ T3: cached.")
    data[task] = route
    write_text(path, yaml.safe_dump(data, sort_keys=True))


def run(args):
    root, pack = args.root.resolve(), args.pack.resolve()
    cfg = root / "configs/filter.yaml"
    job = args.command
    if job == "doctor":
        doctor(root, pack)
    elif job == "data":
        packs.validate_pack(pack)
        print(f"Đạt kiểm tra pack: {pack}")
    elif job == "compare-card":
        packs.compare_card(root, pack)
        set_route(root, "T3", args.route)
    elif job == "check-card":
        packs.check_card(root)
        print("Đạt kiểm tra định dạng")
    elif job == "preview":
        gallery.preview(pack, root / "out/S-02/preview")
    elif job == "filter":
        labels.export_pilot(pack / "sim/pilot", cfg, root / "configs/classes.yaml",
                            root / "labels/S-02_pilot_coco.json", root / "labels/filter_log.csv")
    elif job == "kitti":
        kitti.export_kitti(pack / "kitti", root / "out/kitti")
    elif job == "gallery":
        gallery.gallery(root, pack, args.task, args.version, args.resume)
    elif job == "normalize":
        if args.task == "road":
            require(args.input is not None, ROAD_EXPORT_STEP)
            cvat.normalize(root, pack, args.task, args.input)
            set_route(root, "T5", "cvat" if args.input.suffix.lower() == ".zip" else "offline")
        else:
            require(args.input is not None and args.input.suffix.lower() == ".xml", GENAI_EXPORT_STEP)
            folder, sources, route = genai.source(root, pack)
            spec = genai.label_spec(folder, sources, genai.reviews(root, sources, route))
            boxes = genai.checked_boxes(args.input, spec)
            path = root / genai.LABELS
            cvat.write_xml(path, spec[1], spec[2], boxes)
            print(f"Đã chuẩn hóa {len(boxes)} ảnh → {path}")
    elif job == "genai-import":
        require(args.input is not None, COLAB_ZIP_STEP)
        genai.import_zip(root, args.input)
        set_route(root, "T6", "colab")
        print(f"Đã nhập bốn ảnh → {root / genai.GENERATED}")
    elif job == "route":
        set_route(root, args.task, args.route)
        print(f"Đã chọn tuyến {args.task}: {args.route}")
    elif job == "templates":
        submission.templates(root)
        print("Đã chuẩn bị mẫu bài nộp")
    elif job == "export":
        qc.require_v1_verdict(root, pack)
        labels.export_v2(qc.paths(root, pack, "v1")[1], cfg, qc.paths(root, pack, "v2")[1],
                         root / "out/S-01G_v2_filter.csv")
        print("Đã xuất nhãn v2")
    elif job == "qc":
        qc.draw(root, pack, args.version)
    elif job == "verdict":
        qc.record(root, pack, args.version)


def parser():
    top = argparse.ArgumentParser(description="Day 17 · Công cụ lab chạy trên CPU")
    top.add_argument("--root", type=Path, default=Path.cwd(), help="Thư mục bài nộp")
    top.add_argument("--pack", type=Path, default=Path("data/class_pack"), help="Thư mục chứa pack")
    sub = top.add_subparsers(dest="command", required=True)
    for job in ("doctor", "data", "check-card", "preview", "filter", "kitti", "templates", "export"):
        sub.add_parser(job)
    command = sub.add_parser("compare-card")
    command.add_argument("--route", choices=("cached", "offline"), default="cached")
    command = sub.add_parser("gallery")
    command.add_argument("task", choices=(*cvat.TASKS, "qc", "genai"))
    command.add_argument("--resume", type=Path)
    command.add_argument("--version", choices=VERSIONS, default="v1")
    command = sub.add_parser("normalize")
    command.add_argument("task", choices=(*cvat.TASKS, "genai"))
    command.add_argument("input", type=Path, nargs="?")
    sub.add_parser("genai-import").add_argument("input", type=Path, nargs="?")
    command = sub.add_parser("route")
    command.add_argument("task", choices=submission.ROUTES)
    command.add_argument("route", nargs="?")
    for job in ("qc", "verdict"):
        sub.add_parser(job).add_argument("version", choices=VERSIONS)
    return top


def main():
    configure_cli_output()
    args = parser().parse_args()
    try:
        run(args)
    except ERRORS as error:
        step = GUIDE_STEP
        if args.command == "normalize":
            step = ROAD_EXPORT_STEP if args.task == "road" else GENAI_EXPORT_STEP
        elif args.command == "genai-import":
            step = COLAB_ZIP_STEP
        elif args.command == "gallery" and args.resume:
            step = RESUME_STEP
        print(f"LỖI: {error_message(error, step, pack=args.pack.resolve())}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
