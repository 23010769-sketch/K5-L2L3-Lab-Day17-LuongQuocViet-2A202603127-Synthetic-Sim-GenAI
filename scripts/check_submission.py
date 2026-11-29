"""Public format-only checker."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from simkit.__main__ import ERRORS, error_message
from simkit.io import configure_cli_output
from simkit.submission import SECTIONS, check_routes, check_section


def main():
    configure_cli_output()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--pack", type=Path, default=Path("data/class_pack"))
    parser.add_argument("--section", choices=(*SECTIONS, "all"), default="all")
    args = parser.parse_args()
    root, pack = args.root.resolve(), args.pack.resolve()
    if not root.is_dir():
        print(f"LỖI: thư mục bài nộp {root} chưa có, kiểm tra --root.", file=sys.stderr)
        return 3
    if not (pack / "pack.yaml").is_file():
        print(f"LỖI: {error_message(FileNotFoundError(2, 'Thiếu pack', str(pack / 'pack.yaml')))}",
              file=sys.stderr)
        return 3
    sections = SECTIONS if args.section == "all" else (args.section,)
    checks = [(name, lambda name=name: check_section(root, pack, name)) for name in sections]
    if args.section == "all":
        checks.append(("route", lambda: check_routes(root)))
    errors = 0
    for name, check in checks:
        try:
            check()
        except ERRORS as error:
            errors += 1
            print(f"LỖI [{name}]: {error_message(error, pack=pack)}", file=sys.stderr)
    if errors:
        return 2
    print("Đạt kiểm tra định dạng")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
