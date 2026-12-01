# Checklist

**Mở 08:00 ngày 01/12/2026 · Đóng 12:00 ngày 02/12/2026.**

## Chuẩn bị
- [ ] Xác nhận repo trên GitHub là bản fork và đang public
- [x] Có repo cục bộ; công cụ gán nhãn và parser XML chạy được trên môi trường Python sẵn có
- [x] Đọc `SCENARIO.md`

## Phần 1 · CARLA (50 điểm)
- [x] Đủ 30 ảnh, mỗi ảnh có **Hiện trạng**, **Nhận xét nhãn** và **Cần cải thiện kịch bản**
- [x] Nhận xét riêng theo từng ảnh, có đối chiếu với kịch bản S-01
- [x] Tổng kết cả lô: 3 vấn đề lặp lại, tình huống còn thiếu, đề xuất lần chạy sau

## Phần 2 · Ảnh AI (50 điểm)
- [x] 20–30 ảnh trong `ai_images/`, đủ 5 nhóm, mỗi nhóm ít nhất 4 ảnh
- [x] Gán box `person`, `car`, `bus`; có `ai_images/boxes.xml`
- [x] `report/ai_images.md`: model, prompt, số ảnh sinh và giữ, lỗi thường gặp, so với CARLA

Bộ cuối: 20 ảnh, mỗi nhóm 4 ảnh; 97 box (41 person, 45 car, 11 bus). Kiểm tra 40 ảnh đầu ra, giữ 5 ảnh Colab và 15 ảnh bổ sung, không chọn 20 ảnh Colab. Nhật ký, quyết định chọn và ảnh xem nhanh nằm trong `report/`.

## Nộp
- [ ] `git push`, mở repo trên GitHub thấy đủ file
- [ ] Repo **public**, không có token hay thông tin cá nhân
- [ ] Dán link repo lên LMS trước hạn
