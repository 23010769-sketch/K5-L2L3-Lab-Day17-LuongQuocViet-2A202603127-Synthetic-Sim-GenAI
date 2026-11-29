# Quy tắc làm bài

## Làm cá nhân

- Có thể thảo luận cách dùng công cụ. Mỗi học viên tự xem ảnh, điền phiếu, sửa nhãn, rà QC và ghi lý do trong repo riêng tư.
- Báo đúng số đo, frame, seed và lỗi quan sát được. Hold có căn cứ được tính điểm theo [RUBRIC.md](RUBRIC.md). Giữ mẫu và phán quyết v1 khi làm v2.
- Có thể dùng AI để hỏi về khái niệm, câu lệnh và thông báo lỗi. Kiểm chứng gợi ý bằng dữ liệu được giao. Tự xem ảnh, chọn quyết định và viết lý do. Chỉ dùng công cụ được lớp cho phép để mở hoặc chia sẻ dữ liệu, bài làm và thông tin truy cập.

## Tệp được sửa

- Điền `scenarios/S-02.yaml`, `configs/filter.yaml`, `genai/prompts.yaml` và các mẫu trả lời trong [GUIDE.md](GUIDE.md). Sửa nhãn trong gallery hoặc CVAT, điền review và QC rồi lưu đúng tệp bài nộp.
- Giữ nguyên dữ liệu và tên tệp dưới `data/class_pack/`. Giữ nguyên `simkit/`, `scripts/` và các cấu hình tham chiếu. Khi gặp lỗi công cụ, lưu thông báo và báo nhóm giảng dạy.
- Giữ repo **private**. Chỉ cấp quyền cho tài khoản chấm được lớp chỉ định. Không đưa token, mật khẩu, tệp `.env`, họ tên, email cá nhân, mã học viên hoặc dữ liệu cá nhân vào repo. Dùng tên tài khoản và địa chỉ GitHub noreply cho tác giả commit theo [SUBMISSION.md](SUBMISSION.md). Thông tin nhận diện điền trên LMS.

## Dữ liệu và giấy phép

- Pack mô phỏng ghi công **CARLA Simulator (CC BY)** cho tài sản CARLA. Giữ `ATTRIBUTION.csv` và các thông báo trong pack. Xem [thông báo CARLA](data/class_pack/LICENSES/CARLA.txt).
- Stable Diffusion 1.5 dùng **CreativeML OpenRAIL-M**. Giữ [thông báo SD 1.5](genai/SD15.md) và provenance đi kèm ảnh. Tuân thủ các điều khoản sử dụng ghi trong thông báo.
- Dùng pack và kết quả trong phạm vi lớp. Không đăng công khai ảnh, nhãn, bài làm hoặc repo.
