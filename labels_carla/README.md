# Nhãn CARLA của 30 ảnh review

Nhãn do mô phỏng tự sinh cho đúng 30 ảnh trong `report/carla_review.md`. Tên file trùng tên ảnh.

| Loại nhãn | File | Nội dung |
|---|---|---|
| Bounding box 2D | `objects.json` → `bbox_xywh` | `[x, y, rộng, cao]` bao phần nhìn thấy; `null` nếu bị che hoàn toàn |
| Lớp | `objects.json` → `class` | `person`, `car`, `bus` |
| Instance segmentation | `instance/` | PNG 16-bit, giá trị pixel = `instance_id`, 0 là nền |
| Semantic segmentation (3 lớp) | `class/` | PNG 8-bit: 0 nền, 1 `person`, 2 `car`, 3 `bus` |
| Visibility | `objects.json` → `visibility` | Pixel nhìn thấy / pixel của cả đối tượng khi không bị che |
| Ảnh xem nhanh | `overlay/` | RGB tô mask, vẽ box, ghi lớp, id và visibility |

File trong `instance/` và `class/` trông gần như đen khi mở bằng trình xem ảnh vì giá trị pixel nhỏ; xem `overlay/`.

Lô này không có depth, LiDAR hay semantic cho đường, nhà, cây.

Dùng nhãn trong thư mục này. `data/class_pack/road/qc/v1.json` là nhãn cũ có chứa lỗi, không dùng cho bài.
