# Kịch bản sinh dữ liệu

## A. Lô CARLA (đã sinh sẵn): S-01 · Người băng qua đường trước xe buýt, đêm mưa

Mục đích: dữ liệu huấn luyện nhận diện `person`, `car`, `bus` cho ca hiếm và nguy hiểm: xe buýt chắn ngang tầm nhìn, người đi bộ băng qua.

| Nhóm | Giá trị yêu cầu |
|---|---|
| Mô phỏng | CARLA 0.9.16, bản đồ Town03, seed 1729 |
| Thời điểm | Mặt trời −8° (chập tối) |
| Thời tiết | Mưa 42, mây 66, sương 12 (thang 0–100) |
| Mật độ | Tối đa 40 xe, 20 người đi bộ |
| Camera | Gắn trên xe: trước 1,5 m, cao 1,6 m, pitch −5°, FOV ngang 90°, ảnh 960×540 |
| Xe buýt | Mitsubishi Fuso Rosa, cách xe khoảng 10–12 m, nằm gần như ngang đường |
| Người đi bộ | Người chính băng ngang phía trước xe buýt; ở một số frame có thêm người khuất sau xe buýt |
| Xe khác | Một xe con phía trước và xe chạy tự do trên bản đồ |

Đây là giá trị **yêu cầu**. Việc của bạn là xem ảnh có thực sự đạt kịch bản này không (mưa có thấy không, mật độ có đúng không, cảnh có đa dạng không…).

Thư mục ảnh gốc: `data/class_pack/road/qc/rgb/` (120 ảnh). Bạn review 30 ảnh trong `report/carla_review.md`.

## B. Ảnh AI (bạn tự sinh): bù chỗ lô CARLA còn thiếu, bối cảnh Việt Nam

Sinh 20–30 ảnh góc nhìn camera trên xe (dashcam), chia theo 5 nhóm, **mỗi nhóm ít nhất 4 ảnh**:

| Mã | Kịch bản | Prompt gợi ý |
|---|---|---|
| G1 | Trẻ em xuất hiện từ sau xe buýt đang đỗ | `dashcam photo, Vietnamese residential street, child stepping out from behind a parked bus` |
| G2 | Đêm mưa, người băng qua đường | `dashcam photo, Hanoi street at night, heavy rain, pedestrian crossing, wet road reflections` |
| G3 | Ngõ hẹp ban ngày, nhiều người và xe đỗ | `dashcam photo, narrow Vietnamese alley, parked cars, people walking, daytime` |
| G4 | Sương mù hoặc ngược sáng | `dashcam photo, Vietnamese road in dense fog, bus and cars ahead, person on roadside` |
| G5 | Giờ tan tầm đông đúc | `dashcam photo, crowded Vietnamese city street at rush hour, buses, cars, pedestrians` |

Bạn được sửa prompt hoặc thêm nhóm, miễn là ghi lại trong `report/ai_images.md`.
