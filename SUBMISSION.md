# Nộp bài — Day 17

Mỗi học viên nộp một repo **private** trước **17:30 ngày 01/12/2026**. Có thể đặt tên `K5-L23-DAY17-MA-BAI-SyntheticSimGen`, thay `MA-BAI` bằng mã nộp do lớp cấp hoặc một tên không chứa thông tin cá nhân. Cấp quyền cho tài khoản chấm theo hướng dẫn lớp.

## Tạo repo riêng tư

URL repo lớp được đăng trên [LMS VinUni](https://aithucchien.vinuni.edu.vn) trước giờ học.

**Từ template.** Mở repo lớp bằng URL trên LMS. Chọn **Use this template → Create a new repository**, chọn **Private**, rồi tạo repo. Sao chép URL HTTPS từ nút **Code** của repo riêng tư vừa tạo. Thay cả phần `<URL repo riêng tư của học viên>`, gồm cả dấu `<` và `>`, bằng URL đó. Sau khi clone, cài đặt theo [README.md](README.md).

```sh
git clone <URL repo riêng tư của học viên> day17
cd day17
```

**Nếu đã clone repo lớp hoặc không có nút Use this template.** Nếu chưa clone, dùng lệnh bên dưới. Thay cả phần `<URL repo lớp trên LMS>`, gồm cả dấu `<` và `>`, bằng URL HTTPS trên LMS.

```sh
git clone <URL repo lớp trên LMS> day17
cd day17
```

Tạo repo mới trên GitHub, chọn **Private** và để trống README, giấy phép và gitignore. Chạy lệnh sau trong thư mục đã clone. Thay cả phần `<URL repo riêng tư của học viên>`, gồm cả dấu `<` và `>`, bằng URL HTTPS của repo mới.

```sh
git remote set-url origin <URL repo riêng tư của học viên>
git remote -v
```

GitHub có thể yêu cầu đăng nhập khi clone hoặc push. Dùng hộp đăng nhập hoặc công cụ xác thực của Git, giữ thông tin đăng nhập ngoài repo.

## Đặt thông tin tác giả commit

Sau khi clone, chạy tại gốc repo. Thay `TEN_TAI_KHOAN_GITHUB` bằng tên tài khoản GitHub. Thay `DIA_CHI_GITHUB_NOREPLY` bằng địa chỉ noreply hiển thị trong **Settings → Emails** của GitHub. Dùng địa chỉ noreply để giữ riêng tư email cá nhân. Các thiết lập này chỉ áp dụng cho repo hiện tại.

```sh
git config --local user.name "TEN_TAI_KHOAN_GITHUB"
git config --local user.email "DIA_CHI_GITHUB_NOREPLY"
git var GIT_AUTHOR_IDENT
```

## Kiểm tra và nộp

1. Giữ nguyên `data/class_pack/` đã có trong repo và giữ tệp `route.yaml` do các lệnh tạo. Giữ cả v1 và v2 khi có Hold. Với tuyến dự phòng, dùng tên PNG trong pack ở `genai/review.csv`. Với tuyến Colab, nộp bốn PNG đã nhập và `provenance.json`. Giữ ZIP tải về, model weights, `wheelhouse/` và `out/` ngoài commit.
2. Chạy `python scripts/check_submission.py`. Sửa lỗi cho tới khi thấy `Đạt kiểm tra định dạng`. Dùng `git remote -v` để kiểm tra `origin` trỏ đến repo riêng tư. Dùng `git var GIT_AUTHOR_IDENT` để kiểm tra tên tài khoản và địa chỉ GitHub noreply trước khi commit.
3. Chạy `git add --all`, rồi đọc danh sách từ `git status --short` và `git diff --cached --stat`. Khi danh sách đúng, commit và push.

   ```sh
   git add --all
   git status --short
   git diff --cached --stat
   git commit -m "Nop bai Day 17"
   git push -u origin HEAD
   git status --short
   ```

4. Mở repo trên GitHub. Kiểm tra nhãn **Private**, commit vừa push và các tệp trong cây bên dưới. Xác nhận tài khoản chấm đã được mời. Nộp link trang gốc của repo trên [LMS VinUni](https://aithucchien.vinuni.edu.vn).

## Cây tệp bài nộp

```text
data/class_pack/               # đi kèm repo, giữ nguyên
scenarios/S-02.yaml
configs/filter.yaml
submission/
  T1_when_synthetic.md
  T3_param_check.md
  T4_predict.md
labels/
  S-02_pilot_coco.json
  filter_log.csv
  S-01G_v2.json                 # khi Hold ở v1
kitti_check/T4b_answers.md
cvat/road_fix.xml
genai/
  prompts.yaml
  review.csv
  observation.md
  boxes.xml                    # khi có ảnh keep
  SD15.md
  generated/                   # chỉ tuyến Colab
    provenance.json
    rgb/
      s03-01.png
      s03-02.png
      s03-03.png
      s03-04.png
qc/
  sample_v1.csv
  sample_v2.csv                 # khi Hold ở v1
  rootcause.md                  # điền khi Hold ở v1
  decisions.csv
  release.csv
route.yaml
```
