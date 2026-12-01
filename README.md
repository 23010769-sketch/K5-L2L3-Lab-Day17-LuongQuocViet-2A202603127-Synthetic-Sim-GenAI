# Day 17 · Dữ liệu mô phỏng và ảnh AI

Bài cá nhân. **Mở 08:00 ngày 01/12/2026, đóng 12:00 ngày 02/12/2026.**

Bạn nhận một lô ảnh sinh bằng CARLA theo kịch bản "người băng qua đường trước xe buýt, đêm mưa". Đánh giá lô đó, rồi tự sinh thêm ảnh bằng AI cho những tình huống còn thiếu và gán nhãn.

## Bài làm trong repo

- [Review 30 ảnh CARLA](report/carla_review.md): hiện trạng, nhận xét nhãn, cải thiện từng ảnh và tổng kết cả lô.
- [Báo cáo ảnh AI](report/ai_images.md): 20 ảnh cuối, mỗi nhóm G1–G5 có 4 ảnh; nguồn, prompt và lý do chọn/loại.
- [Nhãn ảnh AI](ai_images/boxes.xml): 97 box, gồm 41 `person`, 45 `car`, 11 `bus`.
- [Xem nhanh ảnh và box](report/ai_labels_contact_sheet.jpg).
- [Kết quả kiểm tra bộ nộp cục bộ](report/validation.json): số ảnh/nhóm, nhãn XML, SHA-256 và liên kết trong báo cáo.

Ảnh cuối gồm 5 ảnh sinh bằng SD 1.5 trên Colab và 15 ảnh tạo bổ sung bằng công cụ OpenAI `image_gen`. Xem hai nhật ký trong báo cáo để đối chiếu nguồn và thông số thực tế. Bộ dữ liệu và báo cáo đã chuẩn bị cục bộ; kiểm tra các mục GitHub/LMS còn lại trong [CHECKLIST.md](CHECKLIST.md) trước khi nộp.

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
