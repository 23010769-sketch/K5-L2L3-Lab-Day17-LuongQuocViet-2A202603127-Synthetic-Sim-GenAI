# Checklist

**Mở 08:00 ngày 01/12/2026 · Đóng 12:00 ngày 02/12/2026.**

## Chuẩn bị
- [ ] Fork repo (public), clone, `pip install -r requirements.txt`
- [ ] Đọc `SCENARIO.md`

## Phần 1 · CARLA (50 điểm)
- [ ] Đủ 30 ảnh, mỗi ảnh có **Hiện trạng**, **Nhận xét nhãn** và **Cần cải thiện kịch bản**
- [ ] Nhận xét riêng theo từng ảnh, có đối chiếu với kịch bản S-01
- [ ] Tổng kết cả lô: 3 vấn đề lặp lại, tình huống còn thiếu, đề xuất lần chạy sau

## Phần 2 · Ảnh AI (50 điểm)
- [ ] 20–30 ảnh trong `ai_images/`, đủ 5 nhóm, mỗi nhóm ít nhất 4 ảnh
- [ ] Gán box `person`, `car`, `bus`; có `ai_images/boxes.xml`
- [ ] `report/ai_images.md`: model, prompt, số ảnh sinh và giữ, lỗi thường gặp, so với CARLA

## Nộp
- [ ] `git push`, mở repo trên GitHub thấy đủ file
- [ ] Repo **public**, không có token hay thông tin cá nhân
- [ ] Dán link repo lên LMS trước hạn
