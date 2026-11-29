# S-01 · Ví dụ kiểm mẫu

Lô mô phỏng người đi bộ băng qua sau xe buýt trong đêm mưa, dự kiến 300 frame. Seed sinh cảnh là 17.

Bảng dưới dùng số liệu minh họa của một lô riêng. Khi làm T8, dùng kết quả rà lô S-01G.

| Giai đoạn | Nhãn | Kiểm mẫu | Quyết định |
|---|---:|---|---|
| Trước lọc | 2.950 | — | — |
| v1 | 2.410 | 3/30 ảnh có lỗi, 10% | Hold |
| v2 | 2.386 | Fresh 1/100 ảnh có lỗi, 1%. Audit 0/3 ảnh có lỗi | Release |

Ví dụ dùng seed lấy mẫu 7. Khi rà v1, ba ảnh có box nhỏ dưới ngưỡng diện tích. Độ phân giải tham chiếu trong cấu hình đã bị nhập sai. Sau khi sửa độ phân giải và xuất lại, v2 giảm 24 box trên toàn lô. Mẫu minh họa v2 có 100 ảnh fresh và ba ảnh audit. Lỗi còn lại trong mẫu fresh là lỗi thường.

