# Mốc tự kiểm — Day 17

Bài cá nhân trên lớp · **13:30–17:30, 01/12/2026**. Các mốc giúp theo dõi tiến độ. Chạy lệnh tại gốc repo, dùng venv Python 3.12. [Hướng dẫn](GUIDE.md) · [Checklist](CHECKLIST.md) · [Nộp bài](SUBMISSION.md)

| Giờ | Mốc | Điểm | Tự kiểm |
|---|---|---:|---|
| 13:30–13:45 | CP0 · Cài đặt, T1 | 4 | `doctor` và `data` đạt. Có bốn lựa chọn và lý do |
| 13:45–14:25 | CP1 · T2 (8), T3 (7) | 15 | `check-card` đạt. Đã xem năm ảnh tham chiếu, ghi đối chiếu camera, sự kiện và fallback |
| 14:25–15:05 | CP2 · T4 (11), T4b (4), T5 (18) | 33 | Có dự đoán tay, COCO và log lọc, câu trả lời KITTI và `cvat/road_fix.xml` |
| 15:05–15:15 | Nghỉ | 0 | |
| 15:15–16:05 | CP3 · T6 | 22 | Bắt đầu prompt và Colab T4. Nếu 15:35 chưa có ZIP, chọn bốn trong tám ảnh dự phòng. Có review, quan sát và box trên ảnh giữ. Checker mục `genai` đạt |
| 16:05–16:55 | CP4 · T8 | 26 | Có phán quyết và hash. Nếu v1 Hold, đã sửa luật, kiểm ảnh mới, kiểm lại ảnh lỗi của v1 và lưu quyết định v2 |
| 16:55–17:15 | Dự phòng | 0 | |
| 17:15–17:30 | Kiểm và nộp bài | 0 | Checker toàn bài đạt. Repo riêng tư có đủ tệp và đã nộp link LMS |
| | **Tổng trên lớp** | **100** | |

## Câu hỏi tự kiểm

- CP1. Phiếu yêu cầu gì và camera đã áp dụng gì? Frame nào có bằng chứng cho sự kiện?
- CP2. Vì sao box một pixel có rộng và cao bằng 1? Vì sao cần ghép các bộ dữ liệu KITTI theo frame id?
- CP3. Chi tiết nào trong ảnh giải thích quyết định giữ, đề xuất sửa cục bộ hoặc loại?
- CP4. Mẫu fresh v2 và audit ca lỗi v1 trả lời hai câu hỏi nào?
- CP4. Lỗi nào lặp lại trong mẫu v1? Dựa vào ảnh nào để đề xuất và kiểm lại thay đổi?
