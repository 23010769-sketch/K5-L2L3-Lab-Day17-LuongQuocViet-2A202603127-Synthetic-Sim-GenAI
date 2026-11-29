# Day 17 Lab — Dữ liệu mô phỏng và ảnh GenAI

AI20k K5 · L2–L3 · Bài cá nhân trên lớp · **13:30–17:30, 01/12/2026**

Bài thực hành đi từ mô tả cảnh đường phố đến kiểm nhãn. Repo đã có ảnh mô phỏng, dữ liệu cảm biến và nhãn gợi ý. Dùng các tệp này để kiểm tra dữ liệu trước khi đưa vào tập huấn luyện.

| Kịch bản | Việc làm và kết quả |
|---|---|
| S-01 · Người băng qua sau xe buýt trong đêm mưa | Đọc ví dụ, rồi dùng lô S-01G để sửa box, lấy mẫu QC và ghi quyết định Release hoặc Hold |
| S-02 · Người qua đường trong đêm sương | Điền phiếu kịch bản, đối chiếu camera và sự kiện, xuất nhãn COCO và kiểm dữ liệu KITTI |
| S-03 · Trẻ em xuất hiện từ sau xe buýt trên phố Việt Nam | Viết prompt, sinh bốn ảnh bằng SD 1.5 trên Colab T4, rà ảnh và gán box cho ảnh giữ. Repo có tám ảnh chung để dự phòng |

## Chuẩn bị

- Laptop Windows hoặc macOS, RAM 8–16 GB, khoảng 2 GB đĩa trống. Các lệnh trên laptop chạy bằng CPU, không cần GPU rời hoặc cài CARLA.
- Python **3.12.x**, Git, trình duyệt và trình soạn thảo UTF-8, ví dụ VS Code.
- Tài khoản Google để chạy Colab T4. Nếu Colab không có GPU hoặc chưa xong lúc 15:35, dùng tuyến dự phòng trong [GUIDE.md](GUIDE.md#cp3--t6--ảnh-genai-s-03).

Cài Python 3.12 và Git trước giờ học. Cần Internet để tải bộ cài và cài thư viện theo cách mặc định.

- Tải bộ cài Python **3.12.x** cho Windows hoặc macOS. macOS không có sẵn lệnh `python3.12`. [Tải Python](https://www.python.org/downloads/)
- Tải bộ cài Git cho hệ điều hành đang dùng. [Tải Git](https://git-scm.com/downloads)

URL repo lớp được đăng trên [LMS VinUni](https://aithucchien.vinuni.edu.vn) trước giờ học. Có thể tạo và clone repo riêng tư trước theo [SUBMISSION.md](SUBMISSION.md).

Trong lệnh clone bên dưới, thay cả phần `https://github.com/VinUni-AI20k/K5-L2L3-Lab-Day17-Synthetic-Sim-GenAI.git`, gồm cả dấu `<` và `>`, bằng URL HTTPS đã đăng. Nếu đã tạo repo riêng tư từ template, dùng URL HTTPS của repo riêng tư của học viên. Nếu đã clone, mở thư mục đó và bỏ qua lệnh clone. Chạy các lệnh làm bài tại thư mục có `requirements.txt`.

### Windows PowerShell

Chạy hai lệnh đầu để kiểm tra đã có Git và Python 3.12. Nếu PowerShell không tìm thấy lệnh, cài chương trình tương ứng rồi mở lại PowerShell.

```powershell
git --version
py -3.12 --version
git clone https://github.com/VinUni-AI20k/K5-L2L3-Lab-Day17-Synthetic-Sim-GenAI.git day17
cd day17
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUTF8 = '1'
python -m pip install -r requirements.txt
python scripts/doctor.py
python -m simkit data
```

Khi mở PowerShell mới, vào lại thư mục `day17`, kích hoạt venv và chạy lại `$env:PYTHONUTF8 = '1'`.

Nếu PowerShell chặn kích hoạt venv, dùng `.\.venv\Scripts\python.exe` thay `python` trong các lệnh cài và làm bài. Nếu lệnh `py` thiếu nhưng `python --version` báo 3.12.x, dùng `python -m venv .venv`.

### macOS

Chạy hai lệnh đầu để kiểm tra Git và Python 3.12. Nếu Terminal không tìm thấy lệnh, cài chương trình tương ứng rồi mở lại Terminal.

```sh
git --version
python3.12 --version
git clone https://github.com/VinUni-AI20k/K5-L2L3-Lab-Day17-Synthetic-Sim-GenAI.git day17
cd day17
python3.12 -m venv .venv
source .venv/bin/activate
export PYTHONUTF8=1
python -m pip install -r requirements.txt
python scripts/doctor.py
python -m simkit data
```

Khi mở Terminal mới, vào lại thư mục `day17`, chạy `source .venv/bin/activate` và `export PYTHONUTF8=1`.

Cài qua Internet bằng `pip install -r requirements.txt` là cách mặc định. Nếu nhóm giảng dạy cấp wheelhouse để dùng offline, đặt nó ở gốc repo và thay riêng lệnh cài:

- Windows PowerShell dùng `python -m pip install --no-index --find-links wheelhouse/win-amd64-py312 -r requirements.txt`.
- macOS dùng `python -m pip install --no-index --find-links "wheelhouse/macos-$(uname -m)-py312" -r requirements.txt`.

Khi thấy `Đạt kiểm tra môi trường` và `Đạt kiểm tra pack`, mở [GUIDE.md](GUIDE.md) và làm theo thứ tự dưới đây. Thư mục `data/class_pack/` đã nằm trong repo clone.

## Thứ tự làm bài

| Giờ ngày 01/12/2026 | Việc | Điểm |
|---|---|---:|
| 13:30–13:45 | Cài đặt và T1 · Chọn dữ liệu cho bốn ca | 4 |
| 13:45–14:25 | T2 · Điền phiếu S-02 (8), T3 · Đối chiếu lần chạy (7) | 15 |
| 14:25–15:05 | T4 · Dự đoán và lọc nhãn (11), T4b · Kiểm KITTI (4), T5 · Sửa road (18) | 33 |
| 15:05–15:15 | Nghỉ | 0 |
| 15:15–16:05 | T6 · Sinh bốn ảnh, rà ảnh và gán box | 22 |
| 16:05–16:55 | T8 · QC, sửa luật và kiểm lại khi Hold | 26 |
| 16:55–17:15 | Dự phòng | 0 |
| 17:15–17:30 | Kiểm bài, push và nộp LMS | 0 |
| | **Tổng trên lớp** | **100** |

Dùng [CHECKLIST.md](CHECKLIST.md) để theo dõi tệp và lệnh. [CHECKPOINTS.md](CHECKPOINTS.md) có mốc tự kiểm. Xem [RUBRIC.md](RUBRIC.md) để biết cách tính điểm và [RULES.md](RULES.md) để biết các tệp được sửa.

## Nộp bài

Nộp link **repo riêng tư của học viên** trước **17:30 ngày 01/12/2026** trên [LMS VinUni](https://aithucchien.vinuni.edu.vn). Repo có pack nguyên vẹn, phiếu YAML, câu trả lời, nhãn COCO/XML, hồ sơ GenAI và CSV QC. Trước khi commit, đặt tên tác giả và địa chỉ GitHub noreply bằng `git config --local` theo [SUBMISSION.md](SUBMISSION.md). Tài liệu đó cũng có cây tệp và cách đặt remote.

```sh
python scripts/check_submission.py
git remote -v
git var GIT_AUTHOR_IDENT
git add --all
git status --short
git diff --cached --stat
git commit -m "Nop bai Day 17"
git push -u origin HEAD
```

Chỉ commit sau khi checker báo `Đạt kiểm tra định dạng`. Kiểm tra `origin` trỏ đến đúng repo riêng tư và tên, email tác giả đúng với cấu hình của bài trước khi commit và push.

## Khi gặp lỗi

| Dấu hiệu | Cách xử lý |
|---|---|
| `python` sai phiên bản hoặc doctor báo thiếu thư viện | Kích hoạt lại venv 3.12 và chạy lại lệnh cài. Có thể gọi trực tiếp Python trong venv |
| Thiếu `pack.yaml`, sai SHA1 | Kiểm tra đang ở gốc repo có `data/class_pack/`. Thử clone lại vào thư mục mới nếu pack thiếu hoặc đã thay đổi. Giữ thư mục đang làm để không mất bài |
| Gallery không hiện ảnh | Mở tệp HTML trong `out/` bằng trình duyệt trên máy. Tạo lại gallery nếu đã chuyển thư mục repo |
| Checker báo `LỖI` | Đọc tên tệp và bước trong thông báo rồi đối chiếu với [GUIDE.md](GUIDE.md). Lưu tệp bằng UTF-8 và chạy lại mục đang làm |
| Colab hết quota, thiếu T4 hoặc chưa có ZIP lúc 15:35 | Dùng bốn trong tám ảnh tại `data/class_pack/genai/fallback/rgb/` theo T6 |

## Thư mục

| Nơi | Nội dung |
|---|---|
| `data/class_pack/` | Pack nguồn, ảnh, cảm biến, pre-label, ảnh dự phòng và thông báo giấy phép |
| `scenarios/`, `configs/`, `examples/` | Phiếu cảnh, tham số camera, luật lọc và ví dụ S-01 |
| `submission/`, `kitti_check/` | Mẫu trả lời |
| `labels/`, `cvat/`, `genai/`, `qc/` | Tệp nhãn, rà ảnh và QC của bài nộp |
| `notebooks/` | Notebook Colab T4 |
| `scripts/`, `simkit/` | Công cụ lệnh |
| `out/` | Kết quả xem tại máy, xuất ra trong lúc làm |
