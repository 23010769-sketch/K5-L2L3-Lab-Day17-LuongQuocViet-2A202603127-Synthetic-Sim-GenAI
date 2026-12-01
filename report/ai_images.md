# Ảnh sinh bằng AI

## Bộ ảnh cuối

Đã chốt **20 ảnh**, chia đủ **5 nhóm, mỗi nhóm 4 ảnh**, để bù các tình huống còn thiếu trong lô CARLA. Bộ cuối có trẻ xuất hiện ở mép xe buýt, người băng qua trong đêm mưa, ngõ hẹp có người và xe đỗ, sương mù, cùng giao thông giờ tan tầm. Ảnh trong `ai_images/` là bản RGB để gán nhãn; ảnh xem nhanh có box được đặt riêng trong báo cáo.

Đã gán **97 box**: **41 person**, **45 car**, **11 bus**. File nộp nhãn: [ai_images/boxes.xml](../ai_images/boxes.xml), định dạng CVAT for images 1.1, task `Day17-ai-images`.

| Nhóm | Kịch bản của bộ cuối | Số ảnh | Nguồn |
|---|---|---:|---|
| G1 | Trẻ xuất hiện một phần từ sau/mép xe buýt đang đỗ, đường dân cư Việt Nam | 4 | image_gen |
| G2 | Đêm mưa, người băng qua đường/vạch sang đường | 4 | image_gen |
| G3 | Ngõ hẹp ban ngày, người đi bộ và xe đỗ | 4 | image_gen |
| G4 | Sương mù ở các mức sáng và khoảng cách khác nhau | 4 | 3 SD 1.5 + 1 image_gen |
| G5 | Phố đông xe giờ tan tầm; có biến thể bus, người đi bộ và người lái xe hai bánh | 4 | 2 SD 1.5 + 2 image_gen |

### Ảnh xem nhanh

![20 ảnh RGB đã chọn](ai_contact_sheet.jpg)

![20 ảnh đã vẽ nhãn: person đỏ, car xanh, bus vàng](ai_labels_contact_sheet.jpg)

## Model / công cụ và số lượng

| Nội dung | Lô Colab | Lô bổ sung |
|---|---|---|
| Model / công cụ | `stable-diffusion-v1-5/stable-diffusion-v1-5`, Diffusers trên Google Colab | Công cụ tạo ảnh OpenAI `image_gen` trong phiên trợ lý |
| Ảnh sinh thành công | 25 | 15 |
| Giữ trong bộ cuối | 5 | 15 |
| Không chọn vào bộ cuối | 20 | 0 |
| Kích thước | 768×432 px | 1672×941 px |
| Thông số được cung cấp | 30 bước, guidance 7,5, `PNDMScheduler`, GPU Tesla T4 | Công cụ không trả tên model cụ thể, seed hoặc số bước; không tự suy đoán các giá trị này |
| Môi trường | Diffusers `0.42.1`, PyTorch `2.14.1+cu130` theo nhật ký | Công cụ tích hợp, không chạy bằng notebook SD 1.5 |

**Tổng cộng có 40 ảnh đầu ra được kiểm tra; giữ 20 và không chọn 20.** Trong lô Colab, 5 ảnh bị loại vì biến dạng nặng/góc nhìn không phù hợp; 15 ảnh khác được thay vì thiếu tình huống chính, ít đối tượng hoặc có ảnh tốt hơn để phủ kịch bản. Một yêu cầu tạo ảnh không trả về ảnh không được tính là một ảnh đầu ra.

Nhật ký nguồn được giữ riêng để không trộn thông số của hai công cụ:

- [generation_log.json](generation_log.json): 25 ảnh Colab, prompt thực tế, seed, model, kích thước và SHA-256. Trường `kept` là trạng thái trước vòng kiểm tra cuối.
- [generation_log_additional.json](generation_log_additional.json): 15 ảnh bổ sung, công cụ, prompt nguyên văn, kích thước và SHA-256; seed/model cụ thể để null khi không được cung cấp.
- [ai_qc.json](ai_qc.json): quyết định giữ/không chọn của đủ 40 ảnh, lý do và số box trên từng ảnh giữ. Đây là danh sách quyết định cuối.

Ảnh bổ sung được tạo bằng công cụ AI theo yêu cầu hoàn thiện lab; không dùng ảnh CARLA hoặc ảnh fallback có sẵn để giả thành ảnh tự sinh. Giấy phép SD 1.5 được lưu tại [CreativeML OpenRAIL-M](../data/class_pack/LICENSES/SD15.md).

## Kiểm tra và gán nhãn từng ảnh giữ

Mỗi ảnh được xem trực tiếp trên RGB, gán box theo phần nhìn thấy rồi rà lại trên ảnh có box. `occluded` chỉ dùng khi vật bị vật khác che; cắt mép ghi bằng `truncated`. Mờ vì sương/mưa không tự động đồng nghĩa với che khuất hình học. Không có mask/visibility ground truth cho ảnh AI.

| Ảnh | person / car / bus | Nhận xét chất lượng và nhãn |
|---|---|---|
| [g1_06.png](../ai_images/g1_06.png) | 2 / 1 / 1 | Trẻ nhỏ hiện một phần cạnh đầu bus, người lớn trên vỉa hè; đường dân cư khô, giữ làm mức che nhẹ. |
| [g1_07.png](../ai_images/g1_07.png) | 2 / 1 / 1 | Trẻ đeo cặp ló khỏi mép trái bus xanh, thân bị che; có người lớn và ô tô đỗ phía đối diện. |
| [g1_08.png](../ai_images/g1_08.png) | 2 / 0 / 1 | Trẻ chỉ lộ đầu, tay và một chân ở mép bus trắng; mức che rõ hơn, không mở box sang thân bị bus che. |
| [g1_09.png](../ai_images/g1_09.png) | 2 / 1 / 1 | Trẻ với cặp sách xuất hiện từ mép minibus, đường sau mưa; một phần thân/chân còn khuất. |
| [g2_06.png](../ai_images/g2_06.png) | 1 / 3 / 1 | Người áo mưa vàng băng trên vạch qua đường, mưa đêm rõ, có car và bus hai bên. |
| [g2_07.png](../ai_images/g2_07.png) | 2 / 1 / 1 | Người cầm ô đi ngang vạch sang đường, đêm mưa, car đỏ và bus xanh; box person không bao cả tán ô. |
| [g2_08.png](../ai_images/g2_08.png) | 4 / 2 / 0 | Hai người áo mưa xanh/cam băng qua, van và sedan đỗ; có người nhỏ trong nền quán, cần kiểm tra box che khuất. |
| [g2_09.png](../ai_images/g2_09.png) | 5 / 1 / 1 | Người áo xám băng ngang trước camera; bus vàng, hatchback và người nền; trời tối, mưa và phản chiếu rõ. |
| [g3_06.png](../ai_images/g3_06.png) | 2 / 2 / 0 | Ngõ hẹp ban ngày, hai người phía trái và hai xe đỗ; vật thể tách biệt, nhà phố và dây điện rõ. |
| [g3_07.png](../ai_images/g3_07.png) | 3 / 2 / 0 | Ngõ chật, một người đi xa và hai người cạnh quán; xe tải giao hàng và hatchback đều thuộc car. |
| [g3_08.png](../ai_images/g3_08.png) | 3 / 2 / 0 | Ngõ hẹp có ba người, xe con xám và van đỏ đỗ; một người đứng trong cửa bị khung cửa che một phần. |
| [g3_09.png](../ai_images/g3_09.png) | 3 / 2 / 0 | Ngõ ban ngày, ba người gồm người mang túi, sedan và xe tải nhỏ; van bị người phía trước che một phần. |
| [g4_02.png](../ai_images/g4_02.png) | 0 / 1 / 0 | Sương buổi sáng và car đỏ; vật thể xa quá nhỏ/mờ được bỏ qua, không ép có bus/người theo prompt. |
| [g4_04.png](../ai_images/g4_04.png) | 0 / 1 / 0 | Sương đêm dày; giữ box phần thân car bên phải còn phân biệt được, không suy box toàn xe chỉ từ đèn. |
| [g4_05.png](../ai_images/g4_05.png) | 0 / 1 / 0 | Đường tách nhánh trong sương, car phía trước có kích thước vừa; giữ để đa dạng nền và khoảng cách. |
| [g4_06.png](../ai_images/g4_06.png) | 2 / 1 / 1 | Sương sáng, bus xanh, hatchback, người ven đường và người lái xe hai bánh xa; chỉ gán phần người nhận diện được. |
| [g5_02.png](../ai_images/g5_02.png) | 0 / 7 / 0 | Lô Colab: nhiều ô tô/van ở phố đông; các xe xa chồng nhau cần occluded, không gán biển hiệu thành vật. |
| [g5_03.png](../ai_images/g5_03.png) | 0 / 7 / 1 | Lô Colab: góc trong xe và nhiều ô tô, bus ở xa; duy trì biến thể phong cách so với ảnh bổ sung. |
| [g5_06.png](../ai_images/g5_06.png) | 4 / 6 / 1 | Giờ tan tầm, hàng xe/bus và người ở trạm; hai người lái xe máy được gán person, không gán xe máy. |
| [g5_07.png](../ai_images/g5_07.png) | 4 / 3 / 1 | Ba sedan, bus và người đi bộ/người lái xe máy; bus chạm mép ảnh, có mẫu cắt mép và che khuất. |

Quy tắc áp dụng:

- `person`: người đi bộ và người đang lái xe hai bánh; gán riêng từng người đủ rõ. Không vẽ box riêng cho xe máy/xe đạp.
- `car`: ô tô con, xe tải, xe van. `bus`: xe buýt/minibus chở khách có hình dạng nhận diện được.
- Box chỉ bao phần cơ thể/thân xe nhìn thấy, không mở sang phần bị che. Với người cầm ô, không gộp cả tán ô thành box người.
- Bỏ vật quá nhỏ (xấp xỉ dưới 20×20 px) hoặc không phân biệt được hình dáng; không suy ra cả chiếc xe chỉ từ đốm đèn. Ảnh có độ phân giải khác nhau được gán theo đúng kích thước gốc, không dùng lại tọa độ của ảnh thay thế.
- Giữ các mẫu có che khuất/cắt mép nhưng còn nhận diện được; chú ý trẻ ở G1, người nhỏ phía sau G2 và người lái xe hai bánh trong G4/G5.

## Lỗi thường gặp và cách xử lý

1. **Thiếu người hoặc sai tương tác dù có trong prompt.** Lô Colab đầu chủ yếu sinh đường và xe: G1 thiếu trẻ sau bus, G2 thiếu người qua đường, G3 thường thành phố rộng ít người. Các ảnh đó không được tính là đạt nhóm chỉ vì tên file có G1/G2/G3; đã thay bằng ảnh có nội dung phù hợp.
2. **Xe méo hoặc ghép hình.** `g1_02.png` có hình xe bất thường ở tiền cảnh; `g5_05.png` có cửa/kính và phối cảnh xe sai rõ. Không chọn hai ảnh này vào bộ cuối.
3. **Sai góc nhìn.** `g1_04.png`, `g2_04.png`, `g4_01.png` có camera sát mặt đường hoặc tiền cảnh không phù hợp; không chọn. Ảnh bổ sung yêu cầu camera ngang tầm người lái và khung kính trước.
4. **Ánh sáng và hiệu ứng quá mạnh.** Sương dày ở `g4_04.png` làm mất chi tiết; giữ một mẫu như ca khó nhưng không vẽ box tưởng tượng cho xe chỉ có đèn. Mưa đêm của G2 có phản chiếu mạnh, cần tách vật khỏi bóng/ánh đèn trên đường.
5. **Chữ và chi tiết nền thiếu tin cậy.** Biển số, chữ biển hiệu và dây điện do AI tạo có thể sai hoặc lặp. Các ảnh chỉ dùng cho bài nhận diện ba lớp, không xem chữ/địa chỉ/biển số là dữ liệu địa điểm thật.
6. **Thiên lệch giữa công cụ.** Ảnh bổ sung thường sạch và có bố cục rõ hơn lô SD 1.5; còn phụ huynh/người lớn trong nhiều ảnh G1. Giữ lại một số mẫu SD 1.5 đạt chủ đề sương/đông xe để đa dạng phong cách, nhưng không coi bộ nhỏ này là đại diện cho mọi tình huống thực tế.

Về prompt: lô đầu dùng đoạn phong cách dài trước mô tả tình huống. Tokenizer SD 1.5 có giới hạn 77 token theo [cấu hình của model](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5/blob/main/tokenizer/tokenizer_config.json), nên cắt phần đuôi là một khả năng làm thiếu chi tiết; không có token count của lượt cũ để khẳng định nguyên nhân. Lô bổ sung đặt rõ đối tượng, vị trí che khuất, bối cảnh và góc camera trong từng yêu cầu, rồi chọn bằng ảnh thực tế.

## So với ảnh CARLA

| Tiêu chí | Nhận xét từ hai lô đã xem |
|---|---|
| Bối cảnh và đa dạng | Ảnh AI có ngõ nhỏ, nhà phố/dây điện, nhiều kiểu xe và trẻ em; bù cho CARLA lặp một bus và một người chính. |
| Mưa, sương và ánh sáng | AI thể hiện rõ hạt mưa, phản chiếu và sương ở một số ảnh; CARLA có đường bóng nhưng mưa khó thấy ở nhiều frame. Độ đẹp của AI không chứng minh thời tiết đúng về vật lý. |
| Kiểm soát tương tác | CARLA có thể điều khiển vị trí, quỹ đạo và thông số scene. AI dễ bỏ người hoặc đổi bố cục; phải sinh lại và chọn khi chưa đúng. |
| Chất lượng hình học | AI có thể méo xe, sai chi tiết hoặc phối cảnh; CARLA nhất quán hơn về mô hình nhưng lô này có bánh bus trông tách mặt đường. |
| Nhãn | CARLA cung cấp mask instance/semantic và visibility; ảnh AI chỉ có box vẽ thủ công, không có độ sâu/visibility thật. |
| Tính liên tục | Bộ ảnh AI là các ảnh độc lập, không dùng như chuỗi theo dõi người đi bộ. Với CARLA có thể thu chuỗi frame có actor và camera đồng bộ. |

Bộ ảnh AI bổ sung độ phủ của năm nhóm, còn đánh giá CARLA chỉ ra nơi cần sửa cách sinh dữ liệu. Không suy ra chất lượng mô hình nhận diện từ bộ ảnh này vì bài không yêu cầu huấn luyện/thử nghiệm mô hình.

## Prompt lô Colab đã dùng

Dưới đây là cách ghép chính xác prompt của cả 25 ảnh ứng viên Colab. Ảnh giữ ở bộ cuối là `g4_02`, `g4_04`, `g4_05`, `g5_02`, `g5_03`; seed tương ứng xem nhật ký.

Chuỗi chung:

```text
realistic forward-facing dashcam photograph from inside a stationary car, Vietnamese street, camera at driver eye level, natural proportions, documentary road safety dataset, realistic vehicle geometry, recognizable pedestrian silhouettes, wheels touching the road,
```

Nối chuỗi chung + phần mô tả nhóm + `, ` + một biến thể:

| Nhóm | Phần mô tả nhóm | Biến thể theo thứ tự 01–05 | Seed |
|---|---|---|---|
| G1 | `residential street in Vietnam, a child stepping out from behind a parked bus, partial occlusion, clear view of the bus and visible part of the child` | overcast morning; late afternoon; light drizzle; side street beside a school; bus near a marked crossing | 173001–173005 |
| G2 | `Hanoi street at night during heavy rain, adult pedestrian crossing the road, visible rain, wet asphalt reflecting streetlights, cars and a bus` | warm streetlights; cool shop lights; zebra crossing; pedestrian in a raincoat; pedestrian holding an umbrella | 173101–173105 |
| G3 | `narrow Vietnamese alley during daytime, parked cars, several people walking, closely spaced houses, limited road width` | soft morning light; overcast noon; afternoon light; small shops along the alley; one parked van near the curb | 173201–173205 |
| G4 | `Vietnamese road in dense fog, a bus and cars ahead, a pedestrian on the roadside, reduced visibility but recognizable foreground subjects` | light mist at dawn; moderate morning fog; dense fog with headlights; fog on a suburban street; low sunlight diffused through mist | 173301–173305 |
| G5 | `crowded Vietnamese city street at rush hour, buses, cars, pedestrians, motorbikes, realistic traffic spacing` | late afternoon; overcast evening; near a bus stop; near a marked crossing; a busy urban junction | 173401–173405 |

Negative prompt của lô Colab:

```text
deformed body, extra limbs, malformed hands, duplicate people, warped vehicles, floating wheels, aerial view, portrait, illustration, cartoon, collage, watermark, bounding boxes, text overlay
```

## Prompt ảnh bổ sung đã dùng

Mỗi mục sau là một lần tạo ảnh độc lập bằng `image_gen`, không phải cắt một ảnh lớn thành nhiều ảnh hoặc chỉnh tên file để đủ số lượng. Các prompt được giữ nguyên văn; thông số không được công cụ cung cấp để null trong nhật ký.

### g1_06.png

```text
Photorealistic single landscape 16:9 dashcam photograph on a quiet residential street in Vietnam in an overcast morning. A parked city bus with engine off at the right curb. A school-age child is standing safely on the sidewalk beside its front corner, partly hidden by the bus, with an adult guardian nearby. A stationary small car is parked further away. Natural proportions, realistic wheels touching the road, Vietnamese houses and shopfronts. Documentary road-safety educational dataset. No accident, no injuries, no danger, no moving vehicles, no annotation boxes, no watermark, no collage.
```

### g1_07.png

```text
A single realistic landscape 16:9 forward-facing dashcam photograph from a stationary car on a quiet Vietnamese residential street in daylight. A blue passenger minibus is parked at the right curb. A school-age child with a red backpack is peeking out from behind the near front corner of the parked minibus, with part of the body concealed, on the wide sidewalk. A parent waits nearby on that same sidewalk. One white compact car is parked on the opposite side. Natural human proportions, realistic vehicle geometry, overhead wires, ordinary townhouses. Peaceful everyday scene. No moving traffic, no accident, no injuries. No annotation, no collage, no watermark.
```

### g1_08.png

```text
One natural documentary dashcam photograph, landscape 16:9, quiet Vietnamese neighborhood in an overcast daytime. View from the front windshield of a stationary car at normal driver eye height. A small white passenger bus is parked at the left curb, facing the camera at a slight angle. A school-age child in a blue shirt is just emerging from behind its front corner on the road side, only the child's head, right shoulder, arm and one leg visible beyond the bus edge, the rest concealed by the bus. An adult waits on the sidewalk next to the bus. Empty nearby lane, no danger or accident. Residential houses, small shops, overhead utility cables. Keep the bus and child large and sharply recognizable. Realistic human proportions, no deformed limbs or wheels. No labels, annotation boxes, text overlay, watermark or collage.
```

### g1_09.png

```text
Generate one realistic landscape dashcam photograph for an educational road safety image set. A quiet residential street in Vietnam after light rain in daylight, forward facing windshield view from a stopped car at 1.6 meter eye level. A yellow-and-white school minibus is parked at the right curb with its front end pointing toward the camera. A school-age child in a green jacket with a schoolbag has stepped partly out from behind the front corner of the minibus, with the bus concealing one side of the child's body; a parent is visible on the sidewalk. A gray compact car is parked farther along the left curb. No moving traffic close to the child, no accident. Wet road, ordinary townhouses and greenery, plausible contact shadows and anatomy. Single 16:9 photograph, no collage, no annotation, no watermark.
```

### g2_06.png

```text
Use case: photorealistic-natural. ONE landscape 16:9 forward-facing dashcam photograph from a stationary car in Hanoi, Vietnam at night in steady heavy rain. An adult pedestrian in a yellow raincoat walks across a marked zebra crossing ahead. A silver compact car is parked at the left curb, and a stationary city bus stands further away at the right curb. Wet asphalt with realistic streetlamp reflections, ordinary narrow Vietnamese shopfronts. Clearly readable separate silhouettes, physically plausible anatomy and vehicle shapes, wheels contact road. Road-safety annotation dataset photograph. No accident or injuries, no annotation boxes, no text overlays, no watermarks, no collage, no exaggerated cinematic blur.
```

### g2_07.png

```text
Generate one realistic 16:9 landscape dashcam photograph, taken from a stationary car at normal driver eye level on a Hanoi street at night in heavy rain. An adult woman carrying a dark umbrella is midway across a marked pedestrian crossing ahead, full visible body and feet contacting the wet road. A red compact car is stopped at the left curb and a blue bus is parked further back on the right. Rain streaks visible under streetlights, wet asphalt reflections, Vietnamese shop houses. The pedestrian is clearly separate from vehicles. Realistic anatomy and vehicle geometry. Quiet controlled road-safety educational scene, no accident. No watermark, no boxes, no captions, no collage.
```

### g2_08.png

```text
One documentary-style landscape 16:9 dashcam photograph from behind the windshield of a stopped car, Hanoi at night during heavy rain. Two adults wearing different raincoats, one blue and one orange, walk across the road from right to left ahead of the camera on a zebra crossing, both large enough to recognize clearly. A white sedan is stopped beyond the crossing at the right side, a small gray van parked at the left curb. Wet road with cool shop lights and warm streetlamp reflections, rain droplets on the upper windshield, ordinary Vietnamese streetscape. Natural anatomy and realistic wheels and scale, no traffic danger. No overlay, watermark or collage.
```

### g2_09.png

```text
A single realistic landscape 16:9 dashcam photograph for a road-safety image dataset. Normal forward windshield view from a stationary car on a Vietnamese city street at night in clearly visible rain. An adult man in a light gray rain jacket walks across a pedestrian crossing from left to right, seen in side profile with full body. A dark hatchback is stopped beyond the crossing and a yellow city bus is parked on the far left. Deep blue night sky, wet asphalt, streetlamp reflections, rain illuminated by headlights, ordinary Hanoi shopfronts. Keep people and vehicles distinct and in natural proportions. No crash, no injury, no annotation, watermark or collage.
```

### g3_06.png

```text
Generate one realistic landscape dashcam photograph, 16:9. A narrow residential alley in Vietnam during daylight. Two adults walking on the side of the alley and two compact cars parked near the buildings, clearly visible and separate. Forward facing camera at normal driver eye level. Ordinary Vietnamese townhouses, overhead utility wires, realistic proportions, natural lighting. No text overlays, no watermarks, no annotation boxes, no collage.
```

### g3_07.png

```text
Generate one natural landscape 16:9 dashcam photograph of a narrow Vietnamese alley during an overcast daytime. Forward view from a stationary car at driver eye level, a little dashboard at the bottom. Three adults: one person walking away near the left side, and two people standing beside a small shop at the right side. A white compact car and a blue delivery van are parked along the alley with limited room to pass. Closely spaced townhouses, awnings, potted plants and overhead wires, ordinary everyday scene. Keep each person separate and large enough for bounding-box annotation. Realistic anatomy and vehicles. No collage, no boxes, no caption, no watermark.
```

### g3_08.png

```text
One realistic 16:9 landscape dashcam photograph looking forward down a narrow Vietnamese residential alley in bright morning light. A gray compact hatchback is parked at the left wall and a small red van is parked farther along the right wall. Two adult pedestrians walk toward the camera along the right side, and one adult stands at a doorway on the left. Camera at normal driver height with a thin dashboard edge at the bottom. Tight buildings, overhead utility wires, shop shutters and greenery. Realistic human poses and vehicle proportions, every foreground object visibly separate, sharp documentary appearance. No annotation boxes, no watermark, no collage.
```

### g3_09.png

```text
Generate one realistic documentary 16:9 landscape dashcam photograph of a narrow Vietnamese alley at midday. View through a stopped car's front windshield at normal driver eye height. Three pedestrians on the sides of the alley, including an older adult carrying a shopping bag, with a parked silver sedan on the right and a parked small white van on the left. Two to four story houses close to the road, small shop awnings and overhead electrical cables, natural shadows. The alley is clearly narrow and pedestrians and parked cars are clearly visible. Realistic limbs and wheels touching the road. No text overlays, annotation boxes, watermark or collage.
```

### g4_06.png

```text
One realistic landscape 16:9 dashcam photograph of a Vietnamese suburban road in morning fog. Forward-facing driver-height windshield view from a stopped car, thin dashboard along bottom. A large blue bus ahead at the right curb, a gray compact car a little ahead in the left lane, and an adult pedestrian in a brown jacket standing on the right roadside beside the bus, clearly separate. Dense fog softens the distant buildings and trees but foreground silhouettes remain recognizable. Headlights and subtle diffuse light, wet asphalt, ordinary Vietnamese townhouses and overhead wires. Realistic body proportions, vehicle geometry and wheels contacting ground. No cinematic exaggeration, no watermark, no labels or collage.
```

### g5_06.png

```text
Generate one realistic landscape 16:9 dashcam photograph of a busy Vietnamese city street at evening rush hour. Normal forward-facing driver-height windshield camera, slight dashboard edge visible. A queue of four compact cars and one full-size city bus, clearly separated, fills the road ahead; two adults stand on the right sidewalk near a bus stop. A few motorbikes with helmeted adult riders travel slowly along the side, with faces and bodies large enough to recognize. Vietnamese shopfronts, utility wires and warm late-afternoon light, plausible lane spacing and natural human anatomy. Dense but orderly ordinary traffic, no collision. No annotation boxes, captions, watermark or collage.
```

### g5_07.png

```text
One natural documentary dashcam photograph, landscape 16:9, crowded urban street in Vietnam at rush hour on an overcast afternoon. View from behind a stationary car's front windshield at normal driver eye height. Three sedans in a short traffic queue, a blue passenger bus alongside them, two adult pedestrians walking on the left sidewalk beside shopfronts, and two motorbikes with adult helmeted riders visible on the right edge of traffic. Clear separate outlines for foreground people and vehicles, natural proportions and realistic wheels. Ordinary signs, awnings, overhead utility cables and leafy trees. Enough room between vehicles, no accident. No labels, boxes, watermark or collage.
```
