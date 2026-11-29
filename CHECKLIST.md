# Checklist — Day 17

Bài cá nhân trên lớp · **13:30–17:30, 01/12/2026** · **100 điểm**. Chạy lệnh tại thư mục gốc repo với venv Python 3.12. Xem chi tiết từng bước trong [GUIDE.md](GUIDE.md).

URL repo lớp được đăng trên [LMS VinUni](https://aithucchien.vinuni.edu.vn). URL repo lớp: https://github.com/VinUni-AI20k/K5-L2L3-Lab-Day17-Synthetic-Sim-GenAI.git. Nếu đã tạo repo riêng tư từ template, dùng URL HTTPS của repo đó.

Trong khung 14:25–15:05, nên làm T4 và T4b từ 14:25–14:45, rồi làm T5 từ 14:45–15:05. Chuyển phần còn thiếu sang 16:55–17:15.

- [ ] **13:30–13:45 · Cài đặt, T1 (4 điểm).** Chạy `git clone https://github.com/VinUni-AI20k/K5-L2L3-Lab-Day17-Synthetic-Sim-GenAI.git day17` nếu chưa clone. Vào repo, tạo venv và chạy `python -m pip install -r requirements.txt`. Chạy `python scripts/doctor.py`, `python -m simkit data` và `python -m simkit templates`. Điền `submission/T1_when_synthetic.md`.
- [ ] **13:45–14:25 · T2 (8), T3 (7).** Điền `scenarios/S-02.yaml`, chạy `python -m simkit check-card`, `python -m simkit compare-card --route cached` và `python -m simkit preview`. Ghi đối chiếu vào `submission/T3_param_check.md`.
- [ ] **14:25–15:05 · T4 (11), T4b (4).** Điền `submission/T4_predict.md` và `configs/filter.yaml`. `python -m simkit filter` ghi COCO và log trong `labels/`. Dùng `python -m simkit kitti` và `out/kitti/report.json` để điền `kitti_check/T4b_answers.md`.
- [ ] **14:25–15:05 · T5 (18).** Dùng `python -m simkit gallery road`. Chỉ dùng CVAT nếu có đủ thông tin trên LMS. Tải XML hoặc ZIP rồi chạy `python -m simkit normalize road "đường/dẫn/road.xml"` với đường dẫn tệp đã tải để có `cvat/road_fix.xml`.
- [ ] **15:05–15:15 · Nghỉ.**
- [ ] **15:15–16:05 · T6 (22).** Điền `genai/prompts.yaml`.
  - Colab. Nhập ZIP bằng `python -m simkit genai-import "đường/dẫn/tệp.zip"`.
  - Dự phòng. Nếu chưa có ZIP lúc 15:35, chạy `python -m simkit route T6 fallback` và chọn bốn trong tám ảnh dự phòng.
  - Điền `genai/review.csv` và `genai/observation.md`. Khi có ảnh `keep`, dùng `python -m simkit gallery genai` để gán box, tải XML và chạy `python -m simkit normalize genai "đường/dẫn/genai.xml"` để lưu `genai/boxes.xml`.
- [ ] **16:05–16:55 · T8 (26).** Chạy `python -m simkit qc v1` và `python -m simkit gallery qc --version v1`. Rà và lưu `qc/sample_v1.csv`, rồi chạy `python -m simkit verdict v1`. Nếu Hold, điền `qc/rootcause.md`, sửa luật, chạy `python -m simkit export` để ghi `labels/S-01G_v2.json`. Lặp ba lệnh QC với `v2` và lưu `qc/sample_v2.csv`. Giữ `qc/decisions.csv` và `qc/release.csv`.
- [ ] **16:55–17:15 · Dự phòng.** Hoàn thành phần còn thiếu và giữ `route.yaml` do lệnh tạo.
- [ ] **17:15–17:30 · Nộp.** Chạy `python scripts/check_submission.py`. Kiểm tra `origin` và tác giả commit. Kiểm danh sách tệp, commit, push và nộp link repo riêng tư lên LMS theo [SUBMISSION.md](SUBMISSION.md).
