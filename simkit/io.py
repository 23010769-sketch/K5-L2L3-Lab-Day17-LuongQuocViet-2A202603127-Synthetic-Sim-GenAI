import csv
import hashlib
import io
import json
import math
import re
import sys
from unicodedata import normalize
from pathlib import Path, PurePosixPath

import yaml


def configure_cli_output():
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(errors="backslashreplace")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_text(path):
    return normalize("NFC", path.read_text(encoding="utf-8-sig"))


def load_json(path):
    return json.loads(read_text(path))


def load_yaml(path):
    text = read_text(path)
    try:
        return yaml.safe_load(text)
    except yaml.YAMLError as error:
        mark = getattr(error, "problem_mark", None) or getattr(error, "context_mark", None)
        line = mark.line + 1 if mark else text.count("\n", 0, getattr(error, "position", 0)) + 1
        raise ValueError(f"Tệp {path} có lỗi YAML ở dòng {line}. "
                         "Kiểm tra dấu hai chấm và thụt lề theo GUIDE.md rồi chạy lại lệnh.") from error


def write_text(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value.replace("\r\n", "\n").replace("\r", "\n"), encoding="utf-8", newline="\n")


def write_json(path, data):
    write_text(path, json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def read_csv(path, columns=()):
    try:
        text = read_text(path)
    except UnicodeDecodeError as error:
        raise ValueError(
            f'{path}: tệp không đọc được bằng UTF-8. Lưu lại dưới dạng "CSV UTF-8" trong Excel '
            'hoặc UTF-8 trong VS Code.'
        ) from error
    stream = io.StringIO(text, newline="")
    # Sniff only the header so decimal commas and notes cannot affect the delimiter.
    header = stream.readline()
    stream.seek(0)
    try:
        delimiter = csv.Sniffer().sniff(header, delimiters=",;").delimiter
    except csv.Error:
        delimiter = ","
    reader = csv.DictReader(stream, delimiter=delimiter, strict=True)
    headers = reader.fieldnames or []
    require(headers and set(columns) <= set(headers) and len(headers) == len(set(headers)),
            f"{path}: thiếu hoặc trùng cột CSV")
    try:
        rows = list(reader)
    except csv.Error as error:
        raise ValueError(f"{path}: CSV sai định dạng ở dòng {reader.line_num}: {error}") from error
    require(all(None not in row and None not in row.values() for row in rows),
            f"{path}: hàng CSV sai số cột")
    return rows


def write_csv(path, fields, rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    write_text(path, stream.getvalue())


def sha1(path, *, normalize_newlines=False):
    if normalize_newlines:
        return hashlib.sha1(path.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")).hexdigest()
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha1").hexdigest()


def number(value):
    percent = False
    if isinstance(value, str):
        value = value.strip().replace("−", "-").replace(",", ".")
        percent = value.endswith("%")
        if percent:
            value = value[:-1]
    result = float(value)
    require(not isinstance(value, bool) and math.isfinite(result), f"Giá trị số không hợp lệ: {value}")
    return result / 100 if percent else result


def safe_file(root, name):
    relative = PurePosixPath(name)
    require(not relative.is_absolute() and relative.parts and ".." not in relative.parts
            and "\\" not in name and ":" not in name, f"Đường dẫn không hợp lệ: {name}")
    path = root.joinpath(*relative.parts)
    require(path.resolve().is_relative_to(root.resolve()), f"Đường dẫn ngoài pack: {name}")
    return path


def id_token(value):
    require(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9_-]+", value),
            f"ID không hợp lệ: {value}")
    return value
