"""Check local dependencies and pack path."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
try:
    from simkit.__main__ import main
except ModuleNotFoundError as error:
    raise SystemExit(f"LỖI: thiếu dependency {error.name}. Xem phần môi trường trong README.md.") from None

if __name__ == "__main__":
    sys.argv.append("doctor")
    raise SystemExit(main())
