# Hướng dẫn thực hành — Day 17

Cài đặt theo [README.md](README.md). Ngoài các thao tác trong Colab, CVAT và trình duyệt, chạy lệnh trong PowerShell hoặc Terminal tại thư mục gốc repo, nơi có `requirements.txt`, với venv Python 3.12.

Điền mỗi câu trả lời vào đúng một dòng Markdown dạng `- Tên trường: nội dung`. Giữ nguyên tên trường và thay `TODO(học viên)` bằng câu trả lời. Tách các số bằng khoảng trắng. Có thể dùng `0.3`, `0,3` hoặc `30%` cho tỷ lệ, và `-` hoặc `−` cho số âm.

Lưu tệp bằng UTF-8. Trong Excel, chọn **CSV UTF-8** khi lưu CSV. Trong VS Code, chọn **Save with Encoding → UTF-8**. CSV chấp nhận BOM và dấu phân cách là dấu phẩy hoặc chấm phẩy. Nếu dùng dấu phẩy làm dấu phân cách, đặt giá trị có dấu phẩy thập phân trong dấu ngoặc kép. Trong YAML, dùng dấu chấm cho số thập phân. Ở các trường tỷ lệ, cũng có thể dùng chuỗi như `min_visible: "30%"`.

Nếu trình duyệt đặt tên lần tải XML sau là `road (1).xml` hoặc `genai (1).xml`, chọn đúng bản vừa tải. Có thể đổi về tên gốc hoặc dùng tên mới trong đường dẫn của lệnh `normalize`.

## Thời gian và điểm

Bài cá nhân · **13:30–17:30, 01/12/2026**. Xem [CHECKPOINTS.md](CHECKPOINTS.md) và [RUBRIC.md](RUBRIC.md).

| Giờ | Mục | Điểm |
|---|---|---:|
| 13:30–13:45 | Cài đặt, T1 | 4 |
| 13:45–14:25 | T2 (8), T3 (7) | 15 |
| 14:25–15:05 | T4 (11), T4b (4), T5 (18) | 33 |
| 15:05–15:15 | Nghỉ | 0 |
| 15:15–16:05 | T6 | 22 |
| 16:05–16:55 | T8 | 26 |
| 16:55–17:15 | Dự phòng | 0 |
| 17:15–17:30 | Kiểm và nộp bài | 0 |
| | **Tổng trên lớp** | **100** |

Trong khung 14:25–15:05, nên làm T4 và T4b từ 14:25–14:45, rồi làm T5 từ 14:45–15:05. Chuyển phần còn thiếu sang 16:55–17:15.

## Quy ước kịch bản

| Mã | Kịch bản | Nguồn | Quy mô trong bài |
|---|---|---|---:|
| S-01 | Người băng qua sau xe buýt, đêm mưa | Mô phỏng | Ví dụ 300 frame |
| S-02 | Người qua đường, đêm sương | Mô phỏng | Phiếu 200 frame, pilot tối đa 20 frame |
| S-03 | Trẻ em xuất hiện từ sau xe buýt, phố Việt Nam | SD 1.5 | Rà soát bốn ảnh |

Bảng này áp dụng khi số liệu trong slide và video khác nhau. Seed sinh cảnh của ví dụ S-01 là 17. Seed lấy mẫu QC là 7. Seed sinh ảnh S-03 nằm trong provenance của từng ảnh. Dùng kết quả học viên trên S-01G riêng biệt với [ví dụ S-01](examples/S-01_demo/README.md).

> **Video khác lab ở đâu?**
>
> - **Kích thước box.** Video lấy hiệu hai đầu. Lab tính cả hai pixel đầu mút, với `w = xmax − xmin + 1` và tương tự cho `h`.
> - **Visibility.** Video minh họa bằng diện tích box chiếu. Lab chia số pixel instance nhìn thấy cho số pixel silhouette chiếu trước khi che khuất và cắt ảnh.
> - **Mẫu kiểm lại.** Video minh họa 100 ảnh. Lab lấy mẫu v2 theo công thức fresh ở CP4 (30 ảnh fresh cho S-01G của lớp) và kiểm lại các ảnh lỗi v1.

## CP0 · Dữ liệu và T1

1. Chạy `python scripts/doctor.py` và `python -m simkit data`. Hai lệnh lần lượt báo `Đạt kiểm tra môi trường` và `Đạt kiểm tra pack`. Pack đã có trong `data/class_pack/`. Nếu SHA1 sai, xem mục xử lý lỗi trong README. Chạy `python -m simkit templates` để tạo mẫu còn thiếu. Khi thấy `Đã chuẩn bị mẫu bài nộp`, mở mẫu T1.
2. Điền `submission/T1_when_synthetic.md` với các dòng `Ca 1` đến `Ca 4`. Sau tên trường ghi `<lựa chọn> | <lý do một câu>`, với lựa chọn là `synthetic`, `thật` hoặc `cả hai`. Ba ca đầu hỏi về dữ liệu huấn luyện, theo thứ tự là trẻ bất ngờ chạy ra từ sau xe đang đỗ, biển báo mới ở Hà Nội và mưa lớn ban đêm. Ca 4 hỏi về dữ liệu dùng để đánh giá mô hình sau huấn luyện. Khi chọn, cân nhắc khả năng thu thập tình huống và mức độ dữ liệu phản ánh bối cảnh sử dụng. Mỗi lựa chọn được so với đáp án được chấp nhận của ca đó. Giảng viên chấm phần lý do riêng. Chuyển sang phiếu S-02 khi đủ bốn dòng.

## CP1 · T2–T3 · Lập phiếu và kiểm lần chạy S-02

Điền sáu nhóm vào `scenarios/S-02.yaml`. Dùng `S-01.yaml` làm ví dụ cấu trúc.

| Nhóm | Khóa | Giá trị mục tiêu S-02 |
|---|---|---|
| Bản đồ | `map` | Town10HD |
| Giờ | `sun_altitude_deg` | −15° |
| Thời tiết | `weather` | rain 0, cloud 90, fog 80 |
| Mật độ | `density` | vehicles 20, walkers 15, special_actors 1 |
| Camera | `camera` | `x: 1.5` m, `z: 1.6` m, pitch −5°, FOV ngang 90°, 1920×1080, theo phiếu #0231 |
| Số frame | `frames` | 10 lượt × 20 frame |

Giữ `purpose: train_only`, seed sinh cảnh trong phiếu và pilot 1 × 20. Điền `special_case` bằng một câu trên một dòng. Mô tả một người đi bộ băng qua trước xe trong sương.

```sh
python -m simkit check-card
python -m simkit compare-card --route cached
python -m simkit preview
```

`check-card` báo `Đạt kiểm tra định dạng` khi phiếu đúng cấu trúc. Nếu có lỗi, đối chiếu tên khóa và camera với `configs/capture_car_0231.yaml`. `compare-card` in các tham số cần đối chiếu và visibility theo frame, rồi ghi tuyến T3 vào `route.yaml`. Dùng `--route cached` như lệnh trên. Cả `cached` và `offline` đều đọc cùng dữ liệu có sẵn trong repo. Mở thư mục `data/class_pack/sim/reference/`, đọc `applied.yaml`, `event.json` và mở năm ảnh trong `rgb/`. Khi thấy `Đã tạo preview`, xem năm overlay của pilot trong `out/S-02/preview/`. Camera ghi theo độ phân giải ảnh kết xuất, còn phiếu #0231 ghi cấu hình thu. Dùng intrinsics của frame khi đọc tọa độ pixel.

Điền `submission/T3_param_check.md` theo đúng ba dòng dưới đây. Có thể dùng `->` thay cho `→`. Tách nhiều tham số trên cùng một dòng bằng dấu chấm phẩy. Ghi `không` nếu không có mục tương ứng. Đối chiếu sự kiện với hình. Chạy `python scripts/check_submission.py --section card` và kiểm tra dòng `Đạt kiểm tra định dạng` trước khi sang T4.

| Dòng | Nội dung sau tên trường |
|---|---|
| `Tham số` | `<khóa đầy đủ> <requested> → <applied>` cho sai lệch không có fallback |
| `Sự kiện` | Các `frame_id` có `visible > 0`, cách nhau bằng khoảng trắng |
| `Fallback` | `<khóa đầy đủ> <requested> → <fallback>` cho tham số đã dùng giá trị dự phòng |

## CP2 · T4, T4b, T5 · Xuất và sửa nhãn

### T4 · Pixel, COCO và visibility

Box của mask lấy `min/max` chỉ số pixel, gồm cả hai đầu. Đổi sang COCO `[x, y, w, h]` với `w = xmax − xmin + 1` và `h = ymax − ymin + 1`. Box được cắt theo biên ảnh. COCO bao phủ khoảng nửa mở `[x, x+w)` và `[y, y+h)`. Visibility là pixel instance nhìn thấy chia tổng pixel của silhouette chiếu trước khi che khuất và cắt ảnh. Lấy diện tích box từ `w × h`.

Điền các dòng dưới đây vào `submission/T4_predict.md`. Ghi mỗi box theo thứ tự `x y w h` và mỗi visibility bằng một tỷ lệ.

| Dòng | Dữ kiện |
|---|---|
| Box 1 | x=10…29, y=20…39 ở 960×540 |
| Box 2 | x=0…0, y=0…0 |
| Box 3 | x=950…959, y=520…539 ở sát biên 960×540 |
| Visible 1 | 30 pixel nhìn thấy trên 100 pixel chiếu |
| Visible 2 | 29 pixel nhìn thấy trên 100 pixel chiếu |

Trong `configs/filter.yaml`, điền `road.min_area_px2` bằng 400 và `road.min_visible` bằng 0.30. Giữ các giá trị còn lại khi làm T4.

| Khóa | Ý nghĩa |
|---|---|
| `ref_resolution` | Chiều rộng và chiều cao ở độ phân giải tham chiếu, tính bằng pixel |
| `road.min_area_px2` | Diện tích box tối thiểu ở độ phân giải tham chiếu |
| `road.min_visible` | Tỷ lệ visibility tối thiểu |
| `min_visible.apply_to` | Danh sách lớp dùng ngưỡng visibility |
| `overlap_review` | `off` tắt cờ. `review` ghi cờ rà soát cho box chồng lấn cần xem lại. Cờ chỉ dùng để rà soát |

Giá trị bằng ngưỡng vẫn đạt. Ngưỡng diện tích bằng 400 px² ở 960×540. Với ảnh khác kích thước, nhân ngưỡng với tỷ lệ diện tích ảnh. Ví dụ 640×360 dùng 177,78 px² và 1920×1080 dùng 1.600 px².

```sh
python -m simkit filter
```

Lệnh in ngưỡng diện tích của từng frame trước dòng tổng kết. Xem số nhãn trước và sau lọc trong dòng `S-02 pilot: … → …`. Mở `labels/S-02_pilot_coco.json` và `labels/filter_log.csv` để kiểm số đếm theo lớp. Mask trống tạo dòng đếm `empty`, projected area bằng 0 hoặc không hữu hạn tạo `invalid`. Instance trùng ID trong cùng frame dừng với LỖI. Kiểm tra cấu hình trước khi chạy lại. Nếu pack lỗi, kiểm lại bằng `python -m simkit data`.

### T4b · Kiểm tra xuất KITTI

Chạy `python -m simkit kitti`. Khi lệnh in số triplet giữ, số triplet bỏ và khoảng intensity, mở `out/kitti/report.json` và `out/kitti/label_2/`. Triplet là bộ RGB, LiDAR và metadata khớp frame id. Điền `kitti_check/T4b_answers.md` theo bảng. So điểm chiếu với ảnh có dấu mốc `out/kitti/overlay_<stem>.png` và calibration. Velodyne dùng trục tiến, trái, lên. Camera dùng trục phải, xuống, tiến. Intensity nằm ở cột thứ tư và được giữ nguyên.

| Dòng | Nội dung sau tên trường |
|---|---|
| `Stem` | `<stem 6 chữ số> thiếu <loại tệp>`, dùng tên stream `rgb`, `lidar` hoặc `meta` |
| `Intensity` | `<min> <max>` |
| `Điểm chiếu` | `<point_index từ 0> <x pixel> <y pixel>` |
| `Hướng` | Một số radian bằng `rotation_y` của xe đi thẳng khỏi camera trong frame mốc |

Trong báo cáo, dùng `dropped`, `intensity` và `marker` cho ba dòng đầu. Dùng `marker.stem` để tìm tệp tương ứng trong `label_2/`. `rotation_y` là số cuối dòng nhãn xe. Sau T4b, chạy `python scripts/check_submission.py --section labels` và kiểm tra dòng `Đạt kiểm tra định dạng`.

### T5 · Sửa road

Dùng gallery offline để rà bộ 12 ảnh road-fix. Trong từng frame, sửa lỗi theo bảng.

| Thao tác | Trường hợp |
|---|---|
| Relabel | Xe con mang lớp `bus` hoặc xe buýt mang lớp `car` |
| Resize | Box rộng hơn biên đối tượng thật |
| Add | Chỉ thêm đối tượng bị bỏ sót khi box có diện tích ít nhất 400 px² và ước lượng bằng mắt cho thấy ít nhất khoảng 30% đối tượng còn nhìn thấy |
| Delete | Trong box không thấy phần nào của đối tượng thuộc lớp đã gán cho box |

Khi một vật bị che một phần, vẽ box sát phần nhìn thấy. Tất cả ảnh road có kích thước 960×540. Rê chuột lên box trong gallery để xem chiều rộng và chiều cao. Lấy chiều rộng nhân chiều cao để kiểm ngưỡng 400 px². Trên ảnh RGB, ước lượng bằng mắt tỷ lệ phần nhìn thấy so với toàn bộ đối tượng. Chỉ giữ box mới khi đạt cả hai ngưỡng. Điểm T5 dựa trên việc ghép box với nhãn tham chiếu theo [RUBRIC.md](RUBRIC.md). Giữ `pid` của pre-label khi sửa. Dùng `source=fixed` cho box thay đổi hoặc thêm mới. Bật `occluded` khi vật khác che và `truncated` khi vật bị cắt ở biên ảnh.

**Gallery offline.**

1. Chạy `python -m simkit gallery road`, mở `out/gallery_road.html` rồi chọn một ảnh.
2. Bấm vào box để sửa lớp, cờ hoặc tọa độ. Lớp và cờ áp dụng ngay. Khi sửa cạnh bằng ô số, bấm **Áp dụng tọa độ**. Kéo trên ảnh để vẽ box mới. Để xóa box, dùng phím Delete (macOS: phím delete/⌫) hoặc nút **Xóa box**. Dùng **Hoàn tác** hoặc Ctrl+Z/Cmd+Z để khôi phục.
3. Rà đủ 12 ảnh rồi bấm **Tải XML**. Nháp có thể được lưu trong trình duyệt. Để mở lại từ tệp đã tải, chạy `python -m simkit gallery road --resume "đường/dẫn/road.xml"`.

Khi cần xem sát biên, lăn chuột, dùng `+`/`-` hoặc bấm **Phóng box đã chọn**. Chọn ở vùng chồng nhau để lấy box nhỏ nhất. Bật **Kéo ảnh** hoặc giữ Shift khi kéo để di chuyển ảnh.

**CVAT nếu được cấp quyền.** Chỉ dùng CVAT nếu giảng viên cung cấp URL, tài khoản và task trên LMS. Task của pack lớp có tên `Day17-road-day17-01`, ghi trong `data/class_pack/road/fix/task.json`. Tệp `cvat/labels_road.json` chứa định nghĩa nhãn để tạo project CVAT. Giữ nguyên tệp này.

Sau khi lưu, chọn **Actions → Export task dataset → CVAT for images 1.1**. Bỏ chọn **Save images**, rồi vào **Requests → Download**. Với ảnh đã rà và không có đối tượng cần gán, giữ phần tử `image` trống trong XML.

```sh
python -m simkit normalize road "đường/dẫn/road.xml"
python scripts/check_submission.py --section cvat
```

Thay đường dẫn mẫu bằng tệp đã tải về. Dùng đuôi `.xml` cho gallery hoặc `.zip` cho CVAT. Lệnh in số ảnh đã chuẩn hóa và ghi `cvat/road_fix.xml`. Checker mục `cvat` báo `Đạt kiểm tra định dạng` khi tệp hợp lệ. Với lỗi sai task hoặc thiếu frame, so tên task được giao và xuất lại.

## CP3 · T6 · Ảnh GenAI S-03

1. Viết prompt tiếng Anh `P-S03-01` trong `genai/prompts.yaml`. Điền sáu phần `scene, time_weather, camera, objects_counts, style, special_case` và `negative`. Mô tả đường dân cư Việt Nam, camera dashcam hướng về trước, một xe buýt đang đỗ và một trẻ em xuất hiện từ sau xe buýt. Dùng cụm từ ngắn để nội dung vừa giới hạn token SD 1.5.
2. Trong Colab, dùng **File → Upload notebook** để mở [tệp notebook](notebooks/Day17_GenAI_Colab.ipynb) từ thư mục `notebooks/` trên máy. Cũng có thể mở qua tab GitHub của Colab nếu Colab đã có quyền vào repo. Chọn **Runtime → Change runtime type → T4 GPU** và chạy từng ô từ trên xuống. Khi Colab hiện hộp chọn tệp, chọn `genai/prompts.yaml` đã điền trên máy. Chỉ cần notebook và tệp prompt để chạy trong Colab. Lưu ZIP do ô cuối tải xuống. Trở về PowerShell hoặc Terminal ở gốc repo để nhập ZIP:

   ```sh
   python -m simkit genai-import "đường/dẫn/tệp.zip"
   ```

   Khi thấy `Đã nhập bốn ảnh`, lệnh đã ghi tuyến `colab`, lưu bốn PNG trong `genai/generated/rgb/` cùng `genai/generated/provenance.json` và điền sẵn tên ảnh vào mẫu review còn trống.

   **Khi Colab không dùng được hoặc chưa có ZIP vào 15:35.** Vẫn hoàn thành thẻ prompt. Chạy `python -m simkit route T6 fallback` và kiểm tra dòng `Đã chọn tuyến T6: fallback`. Chọn bốn ảnh khác nhau trong tám PNG tại `data/class_pack/genai/fallback/rgb/`, gồm hai ảnh có đối tượng nhìn rõ để gán box. Điền bốn tên tệp vào `genai/review.csv` đã tạo ở CP0. Dùng `data/class_pack/genai/fallback/provenance.json` để tra prompt và seed thực tế của từng ảnh dự phòng. Tám ảnh dự phòng đều thiếu cảnh trẻ em xuất hiện từ sau xe buýt. Ghi điểm lệch này vào `reason` cho từng ảnh chọn.
3. Mở bốn PNG và rà từng ảnh theo prompt đã dùng để sinh ảnh đó. Điền một dòng mỗi ảnh trong `genai/review.csv`.

   | Cột | Nội dung |
   |---|---|
   | `file` | Tên tệp PNG, gồm đuôi .png |
   | `count` | Số lượng đối tượng so với prompt |
   | `wheels_limbs` | Hình dạng bánh xe và chi thể |
   | `sign_text` | Chữ trên biển có hợp lý và đọc được nếu hiện rõ |
   | `shadows` | Hướng và hình dạng bóng đổ |
   | `lane_marks` | Hình dạng và tính liên tục của vạch làn |
   | `decision` | `keep` cho ảnh chọn giữ, `inpaint` nếu có lỗi cục bộ có thể sửa, `reject` nếu loại |
   | `reason` | Lý do ngắn, nêu chi tiết quan sát được |

   Điền từng ô checklist bằng `đạt`, `lỗi` hoặc `không áp dụng`. Chỉ ghi đề xuất `inpaint` trong CSV. Chọn tối đa hai ảnh `keep` với tuyến Colab. Với tuyến dự phòng, chọn đúng hai ảnh `keep` có đối tượng `person`, `car` hoặc `bus` đủ rõ để gán box, kể cả khi ảnh lệch prompt. Trong `reason`, nêu điểm lệch nếu có và chi tiết khiến ảnh còn dùng được.
4. Chạy `python -m simkit gallery genai` rồi mở `out/gallery_genai.html`. Mỗi ảnh `keep` mở với khung gán nhãn trống. Vẽ box sát phần nhìn thấy của các đối tượng `person`, `car` và `bus` hiện diện trong ảnh. Dùng **Tải XML**, sau đó chạy `python -m simkit normalize genai "đường/dẫn/genai.xml"` để lưu `genai/boxes.xml`. Khi cần mở lại bản đã lưu, dùng `python -m simkit gallery genai --resume genai/boxes.xml`. Nếu cả bốn ảnh tự sinh đều không đủ điều kiện giữ, ghi lý do từng ảnh và bỏ qua bước XML.
5. Điền `genai/observation.md` cho một ảnh đã rà. Ghi đúng tên ảnh, seed sinh ảnh, prompt và negative đã dùng từ `provenance.json`, rồi viết một câu quan sát cụ thể, ví dụ về vị trí của người so với xe buýt. Chạy `python scripts/check_submission.py --section genai`. Khi thấy `Đạt kiểm tra định dạng`, sang T8. Giữ [thông báo SD 1.5](genai/SD15.md) cùng dữ liệu sinh.

## CP4 · T8 · QC lô S-01G

```sh
python -m simkit qc v1
python -m simkit gallery qc --version v1
```

`qc v1` báo `Đã lấy mẫu v1` và ghi `qc/sample_v1.csv`. Sau lệnh gallery, mở `out/gallery_qc.html` trong trình duyệt. Rê chuột vào box để xem tọa độ và kích thước.

Với mỗi ảnh, bật **Đã kiểm tra**. Lỗi đáng kể gồm box không có vật, nhầm lớp, thiếu box đủ ngưỡng hoặc biên lệch trên 10% cạnh tương ứng. Lỗi box không có vật (`box_khong_co_vat`) xảy ra khi bên trong box không thấy phần nào của đối tượng thuộc lớp đã gán cho box, kể cả khi có đối tượng khác bên trong. Khi rà ảnh RGB, dùng phần vật thể nhìn thấy để nhận ra lớp, kiểm biên và ước lượng diện tích. Tỷ lệ visibility ở T4 cần silhouette chiếu. Nếu có nhiều lỗi, chọn một lỗi critical nếu có. Nếu chỉ có lỗi thường, chọn lỗi đáng kể có bằng chứng rõ nhất. Mỗi ảnh có một loại lỗi và một ghi chú nếu có lỗi. **Lỗi critical** mặc định là `no`. Khi thiếu box của người đang băng qua đường, chọn `thieu_box` và đặt critical là `yes`.

Có thể điền trực tiếp CSV với `checked=yes`, `error_type=none/box_khong_co_vat/sai_lop/box_long/thieu_box/khac`, `critical=yes/no` và `note`. Nếu dùng gallery, khi thanh đếm báo đã rà đủ, bấm **Tải CSV mẫu QC**. Lần tải thứ hai có thể tạo tệp `sample_v1 (1).csv`. Đổi bản vừa tải thành `sample_v1.csv` rồi lưu đè tệp trong `qc/`. Làm tương tự với `sample_v2.csv` khi rà v2.

```sh
python -m simkit verdict v1
```

`verdict` in `HOLD` hoặc `RELEASE` và ghi `qc/decisions.csv` cùng `qc/release.csv`. Mỗi ảnh có lỗi được tính một lần.

Seed lấy mẫu 7 áp dụng trên tên frame đã sắp xếp. Số ảnh fresh là `min(N, max(30, N//10))`. Release khi tỷ lệ fresh ≤ 5%, không có lỗi critical và audit đã hết lỗi. Với 0/30 lỗi, cận trên một phía 95% xấp xỉ 9,5%, nên phán quyết chỉ áp dụng theo quy tắc lab và mẫu đã kiểm.

Nếu v1 là Hold, làm theo các bước sau.

1. Xem các ảnh lỗi trong mẫu đã rà. Ghi tên frame và dấu hiệu lặp lại vào dòng `Mẫu lỗi` trong `qc/rootcause.md`.
2. Đối chiếu dấu hiệu với quy tắc gán nhãn và bảng khóa `configs/filter.yaml` ở T4. Ghi giả thuyết về luật tạo ra lỗi vào dòng `Nguyên nhân`. Ghi thay đổi dự kiến vào dòng `Luật`, rồi sửa cấu hình.
3. Chạy `python -m simkit export` sau khi lưu mẫu v1 và chạy `verdict v1`. Khi thấy `Đã xuất nhãn v2`, mở `out/S-01G_v2_filter.csv` để xem ID, quyết định lọc và cờ `overlap_review` của các box bị loại hoặc được gắn cờ.
4. Tạo mẫu và mở gallery v2 bằng hai lệnh dưới. Xem lỗi cũ đã hết chưa và các box đạt ngưỡng còn được giữ không.

```sh
python -m simkit qc v2
python -m simkit gallery qc --version v2
```

Sau lệnh gallery v2, mở lại `out/gallery_qc.html`. Mẫu v2 gồm ảnh fresh ngoài mẫu v1 và các ảnh lỗi v1 trong nhóm audit. Rà đủ rồi lưu đè `qc/sample_v2.csv` trước khi chạy verdict. Với v1 Release có căn cứ, bỏ qua v2 và chạy lệnh checker bên dưới.

```sh
python -m simkit verdict v2
```

```sh
python scripts/check_submission.py --section qc
```

Nếu checker báo sai hash, đối chiếu phiên bản đã kiểm và nhãn đã xuất trước khi tạo lại quyết định. Giữ Hold nếu mẫu v2 chưa đạt điều kiện Release.

Chạy `python scripts/check_submission.py` và kiểm tra dòng `Đạt kiểm tra định dạng` trước khi nộp bài theo [SUBMISSION.md](SUBMISSION.md).

Nguồn định dạng và model. [CVAT for images 1.1](https://docs.cvat.ai/docs/dataset_management/formats/format-cvat/), [Model card SD 1.5](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5).
