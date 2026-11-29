import xml.etree.ElementTree as ET
from unicodedata import normalize as normalize_unicode
from zipfile import ZipFile

from PIL import Image

from .io import load_json, number, require, safe_file, write_text
from .labels import ROAD

TASKS = {
    "road": ("road/fix", "cvat/road_fix.xml", ROAD),
}
XML_LIMIT = 16 * 1024 * 1024


def task_spec(pack, task, check_images=False):
    folder, _, classes = TASKS[task]
    folder = pack / folder
    task = load_json(folder / "task.json")
    require(isinstance(task["name"], str) and task["name"].strip(), "Tên task trống")
    images = {}
    for row in task["images"]:
        name = row["name"]
        require(name not in images and all(type(row[k]) is int and row[k] > 0
                                          for k in ("width", "height")),
                f"Thông tin ảnh task không hợp lệ: {name}")
        path = safe_file(folder / "rgb", name)
        if check_images:
            with Image.open(path) as image:
                require(image.size == (row["width"], row["height"]), f"Kích thước ảnh sai: {name}")
        images[name] = (row["width"], row["height"])
    require(images, "Task không có ảnh")
    return folder, task["name"], images, classes


def xml_bytes(path):
    if path.suffix.lower() == ".zip":
        with ZipFile(path) as archive:
            members = [item for item in archive.infolist() if item.filename == "annotations.xml"]
            require(len(members) == 1 and members[0].file_size <= XML_LIMIT,
                    "Xuất lại ZIP CVAT for images 1.1, Save images off")
            return archive.read(members[0])
    require(path.suffix.lower() == ".xml" and path.stat().st_size <= XML_LIMIT,
            "Cần ZIP CVAT for images 1.1 hoặc XML từ gallery")
    return path.read_bytes()


def parse_xml(path, name, images, classes):
    raw = xml_bytes(path)
    require(b"\x00" not in raw and b"<!DOCTYPE" not in raw.upper() and b"<!ENTITY" not in raw.upper(),
            "XML cần UTF-8 và không có DTD")
    try:
        doc = ET.fromstring(normalize_unicode("NFC", raw.decode("utf-8-sig")))
    except (ET.ParseError, UnicodeDecodeError) as error:
        raise ValueError(f"{path}: XML sai định dạng. Tải lại XML từ gallery hoặc xuất lại từ CVAT.") from error
    require(doc.tag == "annotations" and doc.findtext("version") == "1.1"
            and not doc.findall("track"), "Cần CVAT for images 1.1")
    require(doc.findtext("meta/task/name") == name, f"Tên task phải là {name}. Mở đúng task rồi xuất lại.")
    found = {}
    for element in doc.findall("image"):
        filename = element.get("name")
        require(filename in images and filename not in found, f"Ảnh lạ hoặc trùng: {filename}")
        w, h = images[filename]
        require((int(element.get("width")), int(element.get("height"))) == (w, h),
                f"Sai kích thước {filename}")
        boxes, pids = [], set()
        for box in element:
            require(box.tag == "box" and box.get("label") in classes
                    and number(box.get("rotation", "0")) == 0, f"{filename}: chỉ nhận rectangle đúng lớp")
            bounds = [number(box.get(key)) for key in ("xtl", "ytl", "xbr", "ybr")]
            x, y, r, b = bounds
            require(0 <= x < r <= w and 0 <= y < b <= h, f"{filename}: box ngoài biên hoặc rỗng")
            attrs = {}
            for attr in box:
                attr_name = attr.get("name")
                require(attr.tag == "attribute" and attr_name in {"pid", "truncated", "source"}
                        and attr_name not in attrs, f"Thuộc tính sai: {attr_name}")
                attrs[attr_name] = attr.text or ""
            pid = attrs.get("pid", "")
            require(not pid or pid not in pids, f"{filename}: pid trùng {pid}")
            pids.add(pid)
            occ = box.get("occluded", "0")
            require(occ in ("0", "1") and attrs.get("truncated", "false") in ("true", "false")
                    and attrs.get("source", "auto") in ("auto", "fixed"), f"Thuộc tính sai: {filename}")
            attrs.setdefault("truncated", "false")
            attrs.setdefault("source", "auto")
            if not pid:
                attrs.pop("pid", None)
            boxes.append({"label": box.get("label"), "bounds": bounds, "occluded": occ, "attributes": attrs})
        found[filename] = boxes
    require(found.keys() == images.keys(),
            f"Thiếu ảnh task: {', '.join(sorted(images.keys() - found.keys()))}. Mở đúng task rồi xuất lại.")
    return found


def write_xml(path, name, images, found):
    doc = ET.Element("annotations")
    ET.SubElement(doc, "version").text = "1.1"
    meta = ET.SubElement(doc, "meta")
    task = ET.SubElement(meta, "task")
    ET.SubElement(task, "name").text = name
    for index, (filename, (w, h)) in enumerate(sorted(images.items())):
        element = ET.SubElement(doc, "image", id=str(index), name=filename, width=str(w), height=str(h))
        for row in found[filename]:
            bounds = dict(zip(("xtl", "ytl", "xbr", "ybr"), map(str, row["bounds"])))
            box = ET.SubElement(element, "box", label=row["label"], occluded=row["occluded"], z_order="0",
                                **bounds)
            for key, value in sorted(row["attributes"].items()):
                ET.SubElement(box, "attribute", name=key).text = value
    ET.indent(doc, space="  ")
    write_text(path, ET.tostring(doc, encoding="unicode", xml_declaration=True) + "\n")


def normalize(root, pack, task, source):
    folder, name, images, classes = task_spec(pack, task)
    found = parse_xml(source, name, images, classes)
    if found == parse_xml(folder / "prelabels.xml", name, images, classes):
        print("CẢNH BÁO: có vẻ chưa sửa nhãn")
    path = root / TASKS[task][1]
    write_xml(path, name, images, found)
    print(f"Đã chuẩn hóa {len(images)} ảnh → {path}")
    return path
