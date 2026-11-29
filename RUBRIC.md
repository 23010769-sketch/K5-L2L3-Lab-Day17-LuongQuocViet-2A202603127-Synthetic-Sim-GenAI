# Rubric — Day 17

Bài cá nhân · **13:30–17:30, 01/12/2026**. Cài đặt và T1 lúc 13:30–13:45, T2–T3 lúc 13:45–14:25, T4–T5 lúc 14:25–15:05, nghỉ 15:05–15:15, T6 lúc 15:15–16:05, T8 lúc 16:05–16:55, dự phòng 16:55–17:15 và nộp lúc 17:15–17:30. Xem [mốc tự kiểm](CHECKPOINTS.md).

| # | Hạng mục | Điểm | Bằng chứng |
|---:|---|---:|---|
| 1 | T1. Phân loại bốn ca và giải thích | 4 | `submission/T1_when_synthetic.md` |
| 2 | T2. Sáu nhóm, camera #0231, số frame | 8 | `scenarios/S-02.yaml` |
| 3 | T3. Tham số camera, sự kiện và fallback | 7 | `submission/T3_param_check.md` |
| 4 | T4. Dự đoán box và visibility (5), cấu hình và xuất lọc (6) | 11 | `submission/T4_predict.md`, `configs/filter.yaml`, COCO và log |
| 5 | T4b. Triplet, intensity, điểm chiếu, hướng | 4 | `kitti_check/T4b_answers.md` |
| 6 | T5. Sửa nhãn road | 18 | `cvat/road_fix.xml` |
| 7 | T6. Kiểm tự động (16), duyệt của giảng viên (6) | 22 | `genai/` |
| 8 | T8. Cờ lỗi và phán quyết v1 (12), nguyên nhân và luật (5), v2 và bản ghi (9) | 26 | `qc/`, cấu hình và nhãn |
| | **Tổng trên lớp** | **100** | |

T5 dùng cùng cách chấm cho CVAT và gallery offline. T6 sinh bốn ảnh trên Colab T4 hoặc, khi cần, chọn bốn trong tám ảnh dự phòng. Cả hai tuyến dùng cùng thang điểm.

## T6 · Sinh ảnh, rà soát và gán box

| Cách chấm | Tiêu chí | Điểm |
|---|---|---:|
| Tự động | Đủ sáu phần của thẻ `P-S03-01` và negative prompt | 3 |
| Tự động | Tệp PNG, kích thước, hash và metadata khớp provenance của tuyến đã chọn. Tuyến Colab khớp thẻ prompt | 5 |
| Tự động | Đúng bốn dòng khác nhau, đủ năm ô checklist, quyết định hợp lệ và có lý do | 4 |
| Tự động | Đúng tập ảnh `keep`, mỗi ảnh có box hợp lệ trong biên và đúng lớp. Trường hợp không có ảnh `keep` ở tuyến Colab, không yêu cầu XML | 3 |
| Tự động | Có một quan sát, tên ảnh, seed và prompt gồm negative khớp provenance | 1 |
| Giảng viên | Checklist, quyết định và lý do phù hợp với chi tiết quan sát được trên bốn ảnh | 3 |
| Giảng viên | Đủ đối tượng nhìn thấy, đúng lớp và box sát biên trên ảnh giữ | 3 |

Với 0 ảnh `keep` ở tuyến Colab, phần kiểm XML vẫn có thể đạt 3 điểm và phần duyệt review vẫn có thể đạt 3 điểm. Phần duyệt chất lượng box nhận 0 điểm. Điểm tối đa của T6 trong trường hợp này là 19/22.

## Công thức và ngưỡng

T1 chấm 0,75 điểm cho mỗi lựa chọn nằm trong đáp án được chấp nhận của ca đó. Lý do hợp lý cho lựa chọn khác vẫn được xem xét trong phần giải thích do giảng viên chấm, tối đa 1 điểm cho cả bốn ca. T3 chấm sai lệch tham số (3), sự kiện (3) và fallback (1). T4b chấm 1 điểm mỗi câu, với sai số cho phép 0,0001 về intensity, 1 px về tọa độ chiếu và 0,01 rad về hướng.

Ở T5, gán đúng lớp và vẽ box sát phần nhìn thấy. Mỗi đối tượng dùng một box. Chú ý người đang băng qua đường.

Ghép box theo frame và lớp với IoU ≥ 0,5. Ưu tiên số cặp hợp lệ rồi đến tổng IoU. Mỗi box ghép tối đa một lần. Box trùng tính dương tính giả. Các phương án hợp lệ đã phân xử được tính theo khóa.

Biên đạt khi sai số mỗi cạnh không vượt quá max(4 px, 5% kích thước tương ứng của box tham chiếu). Metric T5 là F1 trung bình của các lớp có kết quả so khớp hoặc lỗi, nhân với tỷ lệ box đã ghép đạt cả bốn cạnh. T5 trừ một điểm cho mỗi người đang băng qua đường bị bỏ sót theo khóa, trong phạm vi 18 điểm của mục.

Điểm metric được tính bằng `trọng_số × clip((m − b)/(c − b), 0, 1)`. `b` là kết quả pre-label chưa sửa hoặc mốc gốc tương ứng. `c` là mức đồng thuận đã hiệu chỉnh sau đối chiếu độc lập. Bảng `b/c` của pack được đăng trên [LMS VinUni](https://aithucchien.vinuni.edu.vn) trước giờ học. Các lớp vắng được phân bổ lại trọng số.

T8 dùng F1 để chấm cờ có lỗi hay không theo ảnh. Điểm phán quyết dựa trên việc kết quả Release hoặc Hold tính từ CSV có khớp kết quả theo khóa trên cùng mẫu hay không. Ở v1, cờ lỗi đạt tối đa 9 điểm và phán quyết 3 điểm. Phần nguyên nhân và luật lần lượt có 1 và 4 điểm. Ở v2, cờ lỗi đạt tối đa 6 điểm và phán quyết 3 điểm. Release cần tỷ lệ lỗi fresh ≤ 5%, audit hết lỗi và không có lỗi critical. Nếu v1 đủ điều kiện Release theo khóa và phán quyết đúng, phần v2 được công nhận theo bằng chứng v1.

Ở T8, v2 phải loại các box không đạt ngưỡng gán nhãn của lab và giữ các box đạt ngưỡng ở mọi lớp. Cấu hình phải đặt `overlap_review` ở chế độ `review` để ghi cờ rà soát.
