# Day 17 · Dữ liệu mô phỏng và ảnh AI

Bài cá nhân. Làm 2 việc: **review ảnh CARLA** và **tự sinh ảnh AI rồi gán nhãn**.

## Chuẩn bị

Bấm **Fork** trên GitHub (giữ repo **public**), clone repo fork của bạn. Cần Python 3.12, chạy tại thư mục gốc repo:

```bash
pip install -r requirements.txt
```

## Phần 1 · Review 30 ảnh CARLA (50 điểm)

Mở `report/carla_review.md` (VS Code: bấm Preview để thấy ảnh). Với từng ảnh ghi:

- **Hiện trạng:** cảnh gì, ánh sáng, thời tiết, vật thể, che khuất, chỗ nào trông không thật.
- **Cần cải thiện kịch bản:** nên đổi gì khi chạy mô phỏng lần sau (góc camera, vị trí người, loại xe, giờ, thời tiết, mật độ…).

Cuối file tổng kết cho cả lô.

## Phần 2 · Sinh 20–30 ảnh AI và gán nhãn (50 điểm)

1. Sinh ảnh đường phố, nên bù những thứ lô CARLA còn thiếu. Dùng **model hoặc công cụ nào cũng được**.
2. Chép ảnh (PNG, JPG hoặc WEBP) vào `ai_images/`. Giữ 20–30 ảnh dùng được.
3. Mở trình gán nhãn:

   ```bash
   python scripts/label_ai.py
   ```

   Mở `out/label_ai.html`, vẽ box cho `person`, `car`, `bus`. Bấm **Tải XML** và lưu thành `ai_images/boxes.xml`. Sửa tiếp sau đó:

   ```bash
   python scripts/label_ai.py --resume ai_images/boxes.xml
   ```

4. Điền `report/ai_images.md`.

### Gợi ý: Stable Diffusion trên Colab (không bắt buộc)

Chọn **Runtime → T4 GPU**, chạy:

```python
!pip install -q diffusers transformers accelerate
import torch, os
from diffusers import StableDiffusionPipeline

pipe = StableDiffusionPipeline.from_pretrained(
    "stable-diffusion-v1-5/stable-diffusion-v1-5", torch_dtype=torch.float16).to("cuda")
prompts = [
    "dashcam photo, Vietnamese street, child stepping out from behind a parked bus",
    "dashcam photo, Hanoi street at night, heavy rain, pedestrian crossing",
    "dashcam photo, narrow Vietnamese alley, parked cars, people walking, daytime",
]
os.makedirs("ai_images", exist_ok=True)
for i in range(24):
    pipe(prompts[i % len(prompts)], width=768, height=432).images[0].save(f"ai_images/{i:02d}.png")
!zip -r ai_images.zip ai_images
```

## Nộp

Commit, push lên repo fork và nộp **link repo GitHub public** trên LMS. Repo public nên không đưa token, mật khẩu hay thông tin cá nhân vào; commit bằng địa chỉ email GitHub noreply. Repo cần có:

- `report/carla_review.md`
- `report/ai_images.md`
- `ai_images/` (ảnh và `boxes.xml`)

## Chấm điểm

| Mục | Điểm |
|---|---:|
| Nhận xét từng ảnh CARLA, cụ thể, đúng với ảnh | 35 |
| Tổng kết lô và đề xuất kịch bản | 15 |
| Đủ 20–30 ảnh AI, đa dạng tình huống | 15 |
| Box đủ, đúng lớp, sát vật | 25 |
| Ghi model, prompt, nhận xét ảnh AI | 10 |

Ảnh CARLA ghi công CARLA Simulator (CC BY), xem `data/class_pack/ATTRIBUTION.csv`. Nếu dùng Stable Diffusion, tuân thủ giấy phép CreativeML OpenRAIL-M của model.
