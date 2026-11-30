# Day 17 · Dữ liệu mô phỏng và ảnh AI

Bài cá nhân. **Mở 08:00 ngày 01/12/2026, đóng 12:00 ngày 02/12/2026.**

Bạn nhận một lô ảnh sinh bằng CARLA theo kịch bản "người băng qua đường trước xe buýt, đêm mưa". Đánh giá lô đó, rồi tự sinh thêm ảnh bằng AI cho những tình huống còn thiếu và gán nhãn.

| Tài liệu | Nội dung |
|---|---|
| [SCENARIO.md](SCENARIO.md) | Kịch bản sinh dữ liệu CARLA và ảnh AI |
| [GUIDE.md](GUIDE.md) | Hướng dẫn từng bước |
| [CHECKLIST.md](CHECKLIST.md) | Việc cần xong trước khi nộp |
| [labels_carla/](labels_carla/README.md) | Các loại nhãn của 30 ảnh CARLA |

## Nộp

**Fork** repo này, giữ **public**, làm bài và nộp link repo của bạn trên LMS. Repo cần có:

- `report/carla_review.md`
- `report/ai_images.md`
- `ai_images/` (ảnh và `boxes.xml`)

## Chấm điểm

| Mục | Điểm |
|---|---:|
| Nhận xét từng ảnh CARLA và nhãn, cụ thể, đúng với ảnh | 35 |
| Tổng kết lô và đề xuất kịch bản | 15 |
| 20–30 ảnh AI, đủ 5 nhóm kịch bản | 15 |
| Box đủ, đúng lớp, sát vật | 25 |
| Ghi model, prompt, nhận xét ảnh AI | 10 |

Ảnh CARLA ghi công CARLA Simulator (CC BY), xem `data/class_pack/ATTRIBUTION.csv`. Nếu dùng Stable Diffusion, tuân thủ giấy phép CreativeML OpenRAIL-M của model.
