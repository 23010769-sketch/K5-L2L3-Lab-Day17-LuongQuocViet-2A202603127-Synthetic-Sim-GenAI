# Hướng dẫn thực hành

Đọc [SCENARIO.md](SCENARIO.md) trước. Theo dõi tiến độ bằng [CHECKLIST.md](CHECKLIST.md).

## 0. Chuẩn bị

1. Bấm **Fork** trên GitHub, giữ repo **public**.
2. Clone repo fork và cài thư viện (Python 3.12):

   ```bash
   git clone <URL repo fork của bạn> day17
   ```

   ```bash
   cd day17
   ```

   ```bash
   python -m venv .venv
   ```

   Kích hoạt: macOS/Linux dùng `source .venv/bin/activate`, Windows PowerShell dùng `.\.venv\Scripts\Activate.ps1`.

   ```bash
   pip install -r requirements.txt
   ```

## 1. Review 30 ảnh CARLA

Mở `report/carla_review.md` trong VS Code (Preview để thấy ảnh). Mỗi ảnh có kèm ảnh vẽ nhãn (xem [các loại nhãn](labels_carla/README.md)) và điền ba dòng:

- **Hiện trạng:** ánh sáng, thời tiết, vật thể thấy được, che khuất, chỗ trông không thật, và so với kịch bản S-01 đúng hay sai.
- **Nhận xét nhãn:** box và mask có sát vật không, vật nào quá nhỏ hoặc bị che nhiều (visibility thấp) nên giữ hay lọc, có vật nào thấy mà thiếu nhãn.
- **Cần cải thiện kịch bản:** tham số nào nên đổi và đổi thành gì.

Nên viết cụ thể theo từng ảnh, không chép một câu cho cả lô.

| Chưa đạt | Đạt |
|---|---|
| "Ảnh tối, cần sáng hơn." | "Cột cầu che gần hết người đi bộ, chỉ còn thấy đầu. Nên giữ ảnh này làm ca che khuất nhưng thêm vài frame người đã ló ra một nửa." |

Gợi ý cần xem: xe buýt có đặt hợp lý không, người đi bộ có đa dạng không, mưa và mặt đường, mật độ giao thông, nền cảnh lặp lại.

Cuối file viết phần **Tổng kết cả lô**.

## 2. Sinh ảnh AI

Sinh 20–30 ảnh theo 5 nhóm trong [SCENARIO.md](SCENARIO.md). Dùng model hoặc công cụ nào cũng được. Đặt tên theo nhóm (`g1_01.png`, `g2_01.png`…) và chép vào `ai_images/`.

Loại ảnh hỏng nặng (người hoặc xe biến dạng, không phải góc nhìn đường phố) và ghi số ảnh đã loại.

### Stable Diffusion trên Colab (không bắt buộc)

Chọn **Runtime → T4 GPU**, chạy:

```python
!pip install -q diffusers transformers accelerate
import torch, os
from diffusers import StableDiffusionPipeline

pipe = StableDiffusionPipeline.from_pretrained(
    "stable-diffusion-v1-5/stable-diffusion-v1-5", torch_dtype=torch.float16).to("cuda")
prompts = {
    "g1": "dashcam photo, Vietnamese residential street, child stepping out from behind a parked bus",
    "g2": "dashcam photo, Hanoi street at night, heavy rain, pedestrian crossing, wet road reflections",
    "g3": "dashcam photo, narrow Vietnamese alley, parked cars, people walking, daytime",
    "g4": "dashcam photo, Vietnamese road in dense fog, bus and cars ahead, person on roadside",
    "g5": "dashcam photo, crowded Vietnamese city street at rush hour, buses, cars, pedestrians",
}
os.makedirs("ai_images", exist_ok=True)
for name, prompt in prompts.items():
    for i in range(5):
        pipe(prompt, width=768, height=432).images[0].save(f"ai_images/{name}_{i:02d}.png")
!zip -r ai_images.zip ai_images
```

Tải `ai_images.zip` ở thanh Files, giải nén vào repo.

## 3. Gán nhãn

```bash
python scripts/label_ai.py
```

Mở `out/label_ai.html` bằng trình duyệt.

| Lớp | Gồm |
|---|---|
| `person` | Người đi bộ, người đang lái xe hai bánh |
| `car` | Ô tô con, xe tải, xe van |
| `bus` | Xe buýt, xe khách |

- Không gán xe máy, xe đạp.
- Box sát **phần nhìn thấy**; mỗi vật một box.
- Bỏ qua vật quá nhỏ (dưới khoảng 20×20 px).
- Bật `occluded` khi vật bị che.

Rà hết ảnh, bấm **Tải XML**, lưu thành `ai_images/boxes.xml`. Muốn sửa tiếp:

```bash
python scripts/label_ai.py --resume ai_images/boxes.xml
```

Gán xong mới đổi danh sách ảnh thì XML cũ sẽ không mở lại được, nên chốt ảnh trước khi gán.

## 4. Report ảnh AI và nộp

Điền `report/ai_images.md`, rồi:

```bash
git add -A
```

```bash
git commit -m "Nop bai Day 17"
```

```bash
git push
```

Nộp link repo fork (public) trên LMS. Repo public nên không đưa token, mật khẩu hay thông tin cá nhân vào; commit bằng email GitHub noreply.
