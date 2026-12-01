# Report review lô ảnh CARLA

Kịch bản đối chiếu: [S-01](../SCENARIO.md), người băng qua trước xe buýt chắn ngang đường vào chập tối có mưa. Nhận xét dưới đây dựa trên ảnh RGB, ảnh overlay và `labels_carla/objects.json`; đã kiểm tra box, số pixel nhìn thấy và lớp với mask instance/semantic của đủ 30 ảnh. Không dùng nhãn cũ `road/qc/v1.json`.

`visibility` biểu thị tỷ lệ diện tích nhìn thấy về mặt hình học, không biểu thị độ sáng hay khả năng nhận ra vật bằng mắt. Box bao phần nhìn thấy có thể chứa cả nền hoặc vật che ở bên trong hình chữ nhật. Đề xuất giữ/lọc dưới đây là đánh giá cho dữ liệu huấn luyện, chưa thay đổi nhãn gốc. Một ảnh tĩnh không đủ xác nhận vận tốc, hướng di chuyển, khoảng cách chính xác hoặc tổng số actor trên toàn bản đồ.

S-01 yêu cầu người chính ở phía trước xe buýt; người này hiện gần trọn vẹn vẫn có thể phù hợp kịch bản. Nhận xét về thiếu mẫu người bị che một phần là đánh giá độ đa dạng của lô, không phải quy định mọi ảnh phải có người chính bị che. Với actor không có pixel nhìn thấy, RGB và bbox null không đủ để xác định actor ở ngoài khung hay khuất sau vật nào.

Các vị trí như “gần bánh trước/sau” được mô tả theo hình chiếu trên ảnh, không phải tọa độ 3D đã đo. Việc không thấy rõ hạt mưa không chứng minh tham số mưa đã bị đặt sai; ảnh cũng không đủ xác nhận trực tiếp khoảng cách 10–12 m, seed, góc camera hoặc mức mưa 42. Mốc 20×20 px trong hướng dẫn gán nhãn ảnh AI chỉ được dùng làm tham khảo khi đề xuất lọc; bài không quy định một ngưỡng lọc CARLA bắt buộc.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Xe buýt nằm ngang giữa đường, người đi bộ hiện rõ phía trước thân xe; đạt bố cục cơ bản S-01. Trời tối và mặt đường có vùng phản sáng nhưng chưa thấy rõ hạt mưa; bánh xe buýt trông tách khỏi mặt đường, làm giảm tính chân thực. Không thấy xe con rõ trong khung.
- Nhận xét nhãn: Box/mask `bus` và `person` bám phần thân, bánh và dáng người; visibility lần lượt 0,986 và 1,000. Giữ cả hai. Các xe có box null và không có pixel nhìn thấy không nên được vẽ thêm box chỉ dựa vào metadata; chưa thấy đối tượng mục tiêu rõ bị thiếu nhãn trên overlay.
- Cần cải thiện kịch bản: Kiểm tra độ cao spawn, tiếp xúc bánh–đường và thời điểm lấy ảnh sau khi xe ổn định; chưa thể kết luận nguyên nhân vật lý chỉ từ RGB. Thêm các frame người còn sau đầu xe với visibility khoảng 0,3–0,7 để mở rộng độ khó; kiểm tra mức thể hiện của mưa tại camera thay vì chỉ dựa vào đường phản sáng.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Xe buýt chắn ngang cạnh tường đá bên phải; tán cây chồng vùng mái/cửa kính bên trái, thân cây thấy trong vùng kính và dưới gầm nhưng không phủ lên tấm thân xe trắng. Chưa đủ căn cứ xác định cây ở trước, sau hay giao cắt xe. Người gần bánh trước hiện gần trọn, phù hợp một frame người đã ra trước bus; đèn và phản chiếu gợi cảnh tối ẩm, mưa chưa nổi bật.
- Nhận xét nhãn: Mask xe buýt không tô các vùng cây chồng hình, visibility 0,938; box chữ nhật chứa một phần vùng cây bên trong không tự tạo thành lỗi box. Người có box 48×145 px, visibility 1,000, đủ lớn để giữ. Giữ hai nhãn và rà tính hợp lý của bố trí scene; không suy quan hệ chiều sâu của cây chỉ từ mask. Cây không thuộc ba lớp cần gán.
- Cần cải thiện kịch bản: Kiểm tra vị trí tương đối bus–cây–vỉa hè để tránh giao cắt mesh hoặc tiếp xúc nền bất hợp lý. Giữ một số biến thể có cây sau khi kiểm tra scene, bổ sung người lộ một phần ở mép bus và góc camera khác để mở rộng độ phủ che khuất.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Cảnh giao lộ rộng có nhiều cột đèn, xe buýt gần ngang đường và người ở phía trước nửa sau thân xe. Nền ít phương tiện thấy rõ, ánh sáng khá đồng đều so với trời tối; đường phản sáng nhưng chưa thể hiện rõ mưa đang rơi. Dáng người nhỏ hơn ảnh 02 nhưng vẫn dễ nhận ra.
- Nhận xét nhãn: Box người 40×120 px và visibility 0,999, xe buýt 0,987; box/mask khớp các vùng nhìn thấy. Giữ cả hai; không có nhãn xe con nhìn thấy để đánh giá độ đa dạng lớp trong riêng ảnh này.
- Cần cải thiện kịch bản: Bổ sung một xe con ở làn tiếp cận giao lộ, không nằm hoàn toàn sau xe buýt. Chụp thêm giai đoạn người mới ló ra ở mép xe, thay đổi cường độ mưa và nguồn sáng để giảm sự đồng đều của lô.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Cây sát camera ở bên trái che một phần xe buýt; người đứng gần bánh sau, xe con đỏ hiện ở nhánh đường bên phải. Bố cục có thêm lớp `car` so với ba ảnh trước nhưng người vẫn hiện trọn vẹn. Đường có ánh đèn và phản sáng, còn mưa khó quan sát.
- Nhận xét nhãn: Xe buýt visibility 0,926, người 1,000; mask không tô vào thân cây. Xe con id 16 có box 129×39 px, visibility 1,000, đủ thông tin để giữ. Ba lớp thấy rõ đều đã có box; box xe con thấp theo góc nhìn ngang là hợp lý.
- Cần cải thiện kịch bản: Giữ biến thể có cây và xe con nhưng đặt thêm người ở phía đầu xe buýt để tạo che khuất đúng mục tiêu. Thay đổi vị trí xe con trên nhánh đường, lấy nhiều thời điểm trước/trong/sau lúc người ra khỏi vùng khuất.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt rất lớn, đuôi sát mép trái, người hiện toàn thân ở giữa đường; phía phải có vỉa hè và nhiều chậu cây. Bánh xe buýt có cảm giác lơ lửng, cảnh vẫn lặp lại người và loại xe quen thuộc. Mưa chưa rõ dù có nền đường phản sáng.
- Nhận xét nhãn: Giữ bus visibility 0,987 và person 0,999, box/mask phù hợp phần nhìn thấy. Xe con id 4 chỉ còn box 77×5 px, visibility 0,012; nên lọc khỏi tập box huấn luyện thông thường vì chỉ là dải rất mỏng, không mở box ra toàn xe bị che.
- Cần cải thiện kịch bản: Lùi camera hoặc tăng khoảng cách xe buýt để tránh đối tượng chiếm gần hết chiều ngang. Điều chỉnh vị trí xe con để có phần thân nhận diện được, kiểm tra độ cao/tiếp xúc nền của xe buýt và đa dạng người đi bộ.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Xe buýt chắn ngang đoạn đường cong cạnh nhà trắng mái đỏ; người đi bộ ở nửa phải, không bị che. Đường cong tạo biến thể nền nhưng cảnh gần như chỉ có hai đối tượng chính. Mặt đường tối và hơi bóng; chưa đủ dấu hiệu để khẳng định mưa đạt mức yêu cầu.
- Nhận xét nhãn: Bus visibility 0,985 và người 1,000; box người 44×138 px đủ lớn và bám dáng. Giữ cả hai. Những vùng nền nằm giữa chân hoặc trong hình chữ nhật box không phải lỗi mask; chưa thấy vật mục tiêu rõ thiếu box.
- Cần cải thiện kịch bản: Thay đổi vị trí xe buýt tại đoạn cong để người có thể xuất hiện từ vùng khuất ở đầu xe. Thêm xe con nhìn thấy ở phía trước, chụp thêm góc tiếp cận khác và kiểm tra độ cao bánh so với mặt đường cong.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Người đi bộ hiện phía trước vùng giữa thân xe buýt trong hình chiếu; một xe con tối màu bị cắt bởi mép trái và một phần xe khác lộ dưới gầm. Tòa nhà đỏ bên phải tạo bối cảnh giao lộ. Cảnh đa dạng lớp hơn ảnh 06; người gần trọn vẹn, chưa thể hiện giai đoạn chỉ mới lộ một phần từ vùng khuất.
- Nhận xét nhãn: Giữ bus/person với visibility 0,986/1,000. Xe id 12 có box 207×71 px chạm x=0, visibility 0,935: giữ và ghi nhận bị cắt mép ảnh, không kéo box ra ngoài ảnh. Xe id 7 chỉ 82×18 px, visibility 0,183: nên lọc khỏi tập chuẩn hoặc tách làm ca khó.
- Cần cải thiện kịch bản: Dịch xe ở mép trái vào khung một phần để có cả mẫu cắt mép và không cắt mép. Đưa xe bị khuất ra khỏi gầm xe buýt về mặt hình chiếu; thêm người bị che một phần và các mức mưa khác nhau.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Cảnh dưới cầu/hầm, tường gạch trắng và đèn trần rất sáng; xe buýt nằm ngang, người ở gần bánh sau bên trái. Đây là biến thể ánh sáng nhân tạo có ích nhưng mái che khiến khó quan sát mưa S-01. Người vẫn hiện rõ; nền phản sáng mạnh hơn nhiều ảnh ngoài trời.
- Nhận xét nhãn: Giữ bus visibility 0,986 và người 1,000; mask tách được người khỏi thân xe. Xe con id 2 chỉ lộ box 38×9 px, visibility 0,031, nên lọc khỏi tập box thông thường. Box xe buýt không được mở rộng sang cột cầu bên trái.
- Cần cải thiện kịch bản: Lấy thêm frame ở cửa hầm để thấy đồng thời vùng mưa ngoài trời và vùng tối trong hầm. Thử điều chỉnh exposure để giảm chênh sáng giữa tường và người, đặt xe con ở vị trí thấy được thân xe và tạo thêm thời điểm người vừa xuất hiện từ đầu xe buýt.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Xe buýt hơi xiên trước dãy nhà trắng; người ở gần bánh trước, toàn thân dễ thấy. Nền phố khá trống, không thấy xe con rõ. Thời điểm tối phù hợp một phần S-01, nhưng mặt đường và bầu trời chưa cung cấp dấu hiệu mưa rõ ràng; phối cảnh xe và tiếp xúc nền còn thiếu tự nhiên.
- Nhận xét nhãn: Bus visibility 0,988 và người 1,000; box người 43×133 px, giữ cả hai. Mask theo đúng thân và bánh xe, không bao cả bóng trên đường. Không suy ra nhãn thiếu chỉ vì các xe trong metadata có bbox null.
- Cần cải thiện kịch bản: Chụp thêm lúc người còn bị đầu xe che 30–70% diện tích. Đặt một xe con ở làn bên cạnh trong tầm camera, thay đổi góc xe buýt nhẹ và kiểm tra ảnh sau khi xe đã ổn định trên nền.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đường cong cạnh hàng rào và nhà thấp; người đứng trước bánh sau xe buýt. Cảnh ít đô thị dày đặc hơn ảnh 09 nhưng vẫn lặp lại cùng loại xe và người. Phần đường phía trước rộng, thiếu giao thông nhìn thấy; mưa chưa rõ và xe buýt trông chưa bám nền.
- Nhận xét nhãn: Bus visibility 0,980, người 1,000 với box 45×129 px; mask/box đều theo phần nhìn thấy nên giữ. Hàng rào và cỏ thuộc nền, không phải nhãn bị thiếu trong ba lớp mục tiêu.
- Cần cải thiện kịch bản: Dùng đoạn cong để tạo các mức khoảng cách camera–bus khoảng 8, 12 và 18 m trong các lần chạy riêng. Bổ sung người mới ló khỏi mép xe, đổi blueprint/trang phục người và bố trí xe con nhìn thấy trên đường cong.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Xe buýt ở giữa đường thẳng cạnh tường gạch và cột đèn; người nhỏ hơn các ảnh cận nhưng vẫn thấy đủ đầu, thân, chân. Vệt phản sáng trên đường khá rõ, hạt mưa chưa thấy. Bánh xe buýt có khoảng tách thị giác với nền, trong khi người đứng trên mặt đường.
- Nhận xét nhãn: Xe buýt visibility 0,989 và người 1,000; box người 38×115 px vẫn cho thấy đủ dáng để giữ. Nhãn không gộp bóng vào vật. Trong riêng ảnh này chưa có xe con nhìn thấy để bổ sung mẫu lớp `car`.
- Cần cải thiện kịch bản: Giữ mẫu người ở xa hơn nhưng thêm các vị trí gần/xa để thay đổi kích thước box. Ưu tiên sửa tiếp xúc bánh–đường và thêm hiệu ứng mưa nhìn thấy; đặt người một phần sau đầu xe trước khi lấy frame tiếp theo.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Xe buýt chiếm phần lớn chiều ngang trước dãy nhà nhiều tầng; người ở trước bánh sau phía trái. Cảnh tối nhưng thân xe được chiếu khá rõ, nền đường bóng nhẹ và thiếu mưa nhìn thấy. Bố cục cận giúp nhận diện dễ, chưa bổ sung được tình huống người bị xe che.
- Nhận xét nhãn: Bus visibility 0,978, người 1,000; box người 52×146 px đủ chi tiết để giữ. Mask người và xe tách nhau dù box chồng lên nhau; chồng box không đồng nghĩa nhãn trùng. Không thấy xe con rõ cần thêm nhãn.
- Cần cải thiện kịch bản: Tăng khoảng cách camera–bus một ít để có thêm ngữ cảnh đường và xe khác. Giữ một số ảnh cận, bổ sung góc xa và frame người bị che, đồng thời đa dạng ánh sáng thay vì luôn chiếu sáng thân xe khá đồng đều.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Xe buýt gần tường đá bên phải, người ở trước nửa đầu thân xe; tường có mảng sáng mạnh và đường có vùng phản sáng. Có các mảnh xe con bị khuất phía sau xe buýt. Phù hợp một phần về bối cảnh tối và chắn đường; người hiện gần trọn, còn mưa chưa rõ.
- Nhận xét nhãn: Giữ bus 0,989 và person 1,000. Xe id 2 chỉ 80×6 px, visibility 0,028, đề xuất lọc khỏi tập box thông thường. Đã phóng vùng xe id 17: box 23×29 px, visibility 0,265 khớp một mảnh đầu xe tối có đèn, phần lớn xe bị bus che. Chỉ đề xuất giữ riêng làm ca che khuất nặng, không tính như mẫu car nhìn rõ; chưa có căn cứ gọi đây là lỗi nhãn.
- Cần cải thiện kịch bản: Dịch xe con id 17 ra khỏi mép xe buýt để tăng phần thân thấy được; giữ thêm một số frame che nặng để so sánh. Thay đổi vị trí người quanh đầu xe và exposure để giảm vùng tường quá sáng cạnh vùng tối.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Người ở gần bánh sau xe buýt, xe con đỏ phía phải bị cắt ở mép ảnh. Tường đá và đèn đường lặp lại bối cảnh ảnh 13 nhưng xe đỏ tạo thêm mẫu xe nhìn ngang. Mặt đường phản sáng, mưa khó thấy; người chính chưa bị che.
- Nhận xét nhãn: Giữ bus/person visibility 0,987/1,000. Xe id 14 có box 181×59 px, mép phải đúng x=960 và visibility 0,968: giữ phần nhìn thấy, ghi nhận cắt mép ảnh. Không mở box vượt biên; mask không tô các vùng phản sáng trên mặt đường.
- Cần cải thiện kịch bản: Lấy thêm frame khi xe đỏ nằm gọn trong ảnh và khi chỉ lộ một phần để cân bằng mẫu cắt mép. Bổ sung người xuất hiện từ đầu xe buýt và đổi vị trí camera thay vì chỉ đổi vị trí người trên cùng kiểu nền.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Người ở sát đầu xe buýt phía phải cạnh tường đá, phù hợp hơn với vị trí xuất hiện ở mép xe. Tuy nhiên vẫn thấy đủ dáng người, chưa có che khuất đáng kể. Xe buýt gần như ngang đường, nền có đèn và phản chiếu nhưng thiếu dấu hiệu mưa đang rơi.
- Nhận xét nhãn: Box người 38×122 px, visibility 0,999; bus 0,981. Giữ cả hai và không nhầm việc người đứng chồng lên hình xe với bị xe che. Mask đã tách phần chân, thân người khỏi bus; chưa thấy đối tượng rõ khác thiếu nhãn.
- Cần cải thiện kịch bản: Giữ góc này rồi thay đổi thời điểm chụp sớm hơn để người mới lộ đầu hoặc nửa thân tại đầu xe. Chụp cả trước, giữa và sau quá trình xuất hiện để tạo dải visibility, đồng thời đưa một xe con vào khung nhìn.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Ngoài người chính trước đầu xe buýt còn có người áo xanh đứng trên vỉa hè bên phải, cạnh hàng cây và một vật thể màu sẫm. Ảnh có thêm người nhìn thấy so với phần lớn lô, nhưng người phụ cũng hiện gần trọn, chưa tạo mẫu người phụ lộ một phần sau bus. Mặt đường sáng bóng và có vùng sáng gắt ở nền cây; chưa thấy mưa rõ.
- Nhận xét nhãn: Hai người đều có box riêng: id 3 là 48×145 px, visibility 0,999; id 7 là 53×187 px, visibility 1,000. Giữ hai người và bus 0,978. Đây là một trong hai ảnh có thêm người nhìn thấy, không gộp hai người vào một box.
- Cần cải thiện kịch bản: Giữ người trên vỉa hè làm đối tượng nền, thêm vị trí người phụ một phần sau đầu xe buýt trong các frame khác. Giảm chênh sáng vùng bụi cây, thay đổi tuổi/dáng/trang phục và vị trí người chính để tăng độ đa dạng.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Xe buýt lớn nằm ngang trước hàng rào gạch và nhà thấp; người ở gần bánh sau, trên vùng vạch vàng. Thân người khá nổi trên nền xe trắng, không có che khuất đáng kể. Mặt đường có vệt sáng nhưng chưa thấy mưa rõ; loại xe và nhân vật tiếp tục lặp lại.
- Nhận xét nhãn: Bus visibility 0,984, người 1,000, box người 53×148 px; giữ vì vật đủ lớn và mask khớp dáng. Không coi các bóng tối phía gầm là một xe mới nếu không có hình dạng xe rõ; những actor không nhìn thấy giữ bbox null là phù hợp.
- Cần cải thiện kịch bản: Giảm tỷ trọng các frame người trọn vẹn ở bánh sau, tăng frame người sau đầu xe. Đổi blueprint người và màu xe buýt giữa các lần chạy, bổ sung mưa hoặc vệt nước có thể quan sát được ở góc camera.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Xe buýt rất lớn trước hàng rào trắng, người xuất hiện gần giữa ảnh và có kích thước lớn. Đường có mũi tên chỉ hướng và phản sáng mạnh, nhưng không thấy rõ hạt mưa. Bánh xe buýt trông nổi trên nền; người chính hiện gần trọn, nên mức khó chủ yếu đến từ xe chắn đường thay vì che người.
- Nhận xét nhãn: Box người 52×163 px, visibility 1,000; bus 0,986. Giữ hai đối tượng; box xe chứa cả nền dưới gầm là hệ quả của hình chữ nhật, cần dựa vào mask để đánh giá biên thật. Không thấy xe con rõ để thêm nhãn.
- Cần cải thiện kịch bản: Căn lại độ cao xe, kiểm tra va chạm với nền và chờ ổn định trước capture. Bổ sung góc xa hơn để có thêm bối cảnh; lấy frame người còn khuất ở mép trước bus thay vì tiếp tục mẫu người lớn ở giữa thân.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Cảnh giao lộ có đèn tín hiệu đỏ và dãy nhà đối diện; người quay nghiêng nên hình chiếu hẹp. Đường tối có phản sáng nhưng mưa vẫn chưa rõ, ít xe khác nhìn thấy. Xe buýt chắn ngang đạt một phần S-01; từ một frame chưa thể xác nhận người đang băng qua hay tốc độ của họ.
- Nhận xét nhãn: Box người hẹp 27×126 px nhưng visibility 1,000, đây là dáng nhìn nghiêng chứ không phải che khuất nặng; nên giữ. Bus visibility 0,988, mask/box bám phần nhìn thấy. Không lọc người chỉ vì box hẹp khi chiều cao vẫn đủ chi tiết.
- Cần cải thiện kịch bản: Giữ góc nghiêng để đa dạng tư thế, thêm người quay hướng khác và các frame nối tiếp để xác nhận quỹ đạo băng qua. Cho xe con xuất hiện trong vùng camera, đồng thời tăng khả năng thấy mưa dưới ánh đèn giao lộ.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Xe buýt dưới cầu vượt cạnh cột lớn và tường gạch; người ở gần bánh trước bên phải. Trần cầu có ánh vàng, đường phản sáng và thân xe khá sáng so với trời. Người không bị che, bánh xe có cảm giác chưa chạm nền; mái cầu làm tình huống mưa khó quan sát.
- Nhận xét nhãn: Giữ bus 0,986 và person 1,000; box người 41×128 px, mask tách khỏi bánh xe. Cột cầu nằm ngoài mask xe, không có đối tượng rõ cần bổ sung box. Ánh sáng mạnh dưới trần không được hiểu thành visibility cao hơn của vật.
- Cần cải thiện kịch bản: Thêm frame ở rìa mái cầu để đối chiếu vùng có mưa và vùng được che. Kiểm tra độ cao xe trên mặt đường dưới cầu, thay đổi vị trí người quanh đầu xe và thêm xe con trong làn còn lại.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Tại giao lộ có kết cấu cầu/đường trên cao ở phía sau, xe con tối màu với vùng đèn sáng xuất hiện bên trái xe buýt; người ở phía bánh sau. Có tương tác hình chiếu giữa các xe rõ hơn các ảnh chỉ có bus/person, còn người hiện gần trọn. Mặt đường phản sáng, chưa thấy rõ mưa.
- Nhận xét nhãn: Giữ bus 0,985, person 1,000 và xe id 4 có box 129×77 px, visibility 0,580 vì còn phần đầu xe rõ. Xe id 2 chỉ 6×2 px, visibility 0,001, nên lọc. Box xe id 4 chồng bus không phải trùng nhãn; cần giữ mask riêng theo instance.
- Cần cải thiện kịch bản: Giữ biến thể xe con bị che một phần, thêm các mức visibility khoảng 0,3/0,6/1,0 cho xe và người. Đổi vị trí người sang mép trước bus để tình huống nguy hiểm không chỉ là người hiện rõ trước một xe lớn.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Cột cầu lớn che đuôi xe buýt ở bên trái; người ở trước phần đầu xe, không thấy bị cột che đáng kể. Tường phải sáng mạnh, nửa trái tối, tạo chênh sáng rõ. Có ca che xe đáng giữ nhưng chưa có người nhìn thấy nào lộ một phần từ sau bus; cảnh trong mái che khó thể hiện mưa S-01.
- Nhận xét nhãn: Bus visibility 0,862, mask ngắt đúng tại vùng cột; box vẫn bao cả khoảng che bên trong là hợp lý. Người visibility 1,000, box 44×137 px, giữ. Không vẽ bù phần xe bị cột che, không tự gán che khuất cho người chỉ vì cảnh có cột.
- Cần cải thiện kịch bản: Giữ cột trong một phần lô và thêm camera lệch sang phải/trái để có mức che xe khác nhau. Tạo frame người bị đầu xe che một phần; thử điều chỉnh exposure để giảm chênh sáng giữa tường và bóng cột, mở rộng cảnh ra cửa hầm có mưa.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Xe buýt dưới kết cấu cầu sáng vàng, cạnh tòa nhà đỏ và hàng rào xanh; người ở giữa đường trước thân xe. Bố cục người và bus rất giống nhiều ảnh ngoài trời dù nền thay đổi. Đường phản sáng mạnh nhưng mưa không rõ; bánh xe có cảm giác tách nền.
- Nhận xét nhãn: Giữ bus visibility 0,984 và người 1,000; box người 49×153 px và mask bám hình dáng. Không có xe con rõ trong ảnh, nên ảnh này tiếp tục làm tỷ trọng `bus` và `person` vượt `car`. Không xem kết cấu cầu là nhãn thiếu.
- Cần cải thiện kịch bản: Kiểm tra vị trí xe và chờ ổn định sau spawn. Giảm số frame có cùng bố cục người trước giữa thân xe; thêm người bị che ở mép xe, một xe con nhìn thấy và các góc camera có vùng mưa ngoài mái cầu.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Cột cầu giữa ảnh che một phần lớn thân xe buýt, còn người xuất hiện trong vùng bóng rất tối trước cột, khó nhận ra trên RGB. Đường cong và các cột lặp phía xa tạo nền phức tạp. Đây là ca thiếu tương phản có giá trị, nhưng không thể coi độ tối là bằng chứng người bị che hình học; mưa dưới mái cầu không rõ.
- Nhận xét nhãn: Bus visibility 0,660, mask loại vùng cột; box bao hai phần xe nhìn thấy nên có khoảng cột ở giữa. Người có box 53×150 px và visibility 1,000 theo nhãn, dù RGB rất tối. Giữ như ca khó về ánh sáng, phóng to để rà dáng; không sửa visibility theo cảm giác tối.
- Cần cải thiện kịch bản: Giữ một số ảnh tối như mẫu khó, thêm frame người bước khỏi bóng cột và frame có đèn hắt nhẹ để so sánh. Tạo riêng ca người thực sự sau xe với visibility thấp, đồng thời đưa một phần khung ra khỏi mái che để thấy mưa.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Giao lộ có vạch sang đường rõ, xe buýt nằm xiên chắn lối và người trước nửa đầu xe. Xe con đỏ lộ bên phải phía sau bus; người tối hơn nền đường, nhưng vẫn thấy toàn thân. Phù hợp vị trí sang đường hơn nhiều ảnh khác, còn mưa và che người chưa rõ.
- Nhận xét nhãn: Giữ bus 0,987 và person 1,000. Xe id 6 có box 57×36 px, visibility 0,457: giữ làm mẫu xe bị che một phần, box chỉ bao phần xe lộ ra. Xe id 2 chỉ 3×3 px, visibility 0,002, nên lọc vì không còn thông tin nhận diện.
- Cần cải thiện kịch bản: Giữ vạch sang đường và xe con phía sau, thêm các frame người mới nhô ra từ đầu xe. Điều chỉnh chiếu sáng người vừa đủ thấy silhouette và bổ sung hiệu ứng mưa dưới đèn để khác với mẫu đường chỉ có bề mặt bóng.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Cảnh dưới cầu, người ở giữa đường trước thân xe; nền trái có một xe rất nhỏ ở xa. Xe buýt lớn, đường phản sáng mạnh và bánh trông chưa bám nền. Kích thước người khác hẳn xe xa, nhưng vẫn là mẫu người hiện toàn thân; không thấy rõ mưa đang rơi.
- Nhận xét nhãn: Giữ bus 0,987 và người 1,000. Xe id 4 có visibility 1,000 nhưng box chỉ 9×4 px, nên lọc vì quá nhỏ: nhìn thấy toàn bộ không đồng nghĩa đủ thông tin huấn luyện. Mask/box khớp pixel nhìn thấy; không mở rộng box xe xa bằng suy đoán.
- Cần cải thiện kịch bản: Cho xe xa tiến vào vùng đủ lớn, ví dụ box ít nhất khoảng 20×20 px. Căn độ cao xe buýt trên nền, thay đổi vị trí người quanh đầu xe và bổ sung frame ngoài mái cầu để có tín hiệu mưa trực tiếp.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Một cột/tường lớn chiếm bên trái và che đuôi xe buýt; người đứng sát mép vùng tối gần bánh sau, rất khó phân biệt trên RGB. Nửa phải có tường đá sáng và đường phản chiếu. Ca này khó do bóng tối và vật tiền cảnh, nhưng chưa chứng minh được người đang ló ra từ sau đầu xe buýt.
- Nhận xét nhãn: Bus visibility 0,797, mask không tô vùng cột. Người có box hẹp 29×131 px và visibility 1,000; giữ như ca thiếu sáng, cần phóng to khi rà. Không nhầm thân người tối với phần xe hoặc tự lọc vì cho rằng cột đã che gần hết người khi nhãn không thể hiện điều đó.
- Cần cải thiện kịch bản: Lấy thêm vị trí camera lệch vài độ để người tách khỏi nền tối, thêm frame trước/sau khi họ đi khỏi mép cột. Tạo ca người bị bus che thực sự một phần; cân lại exposure và giới hạn tỷ lệ ảnh quá tối trong lô.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Xe buýt chắn ngang phố trước dãy nhà nhiều tầng; người chính gần đầu xe, người phụ mặc đồ tối đứng trên vỉa hè sát mép phải. Đây là biến thể có hai người, song cả hai đều hiện rõ, chưa phải người phụ khuất sau bus. Ánh đèn và đường phản sáng phù hợp cảnh tối, mưa chưa rõ.
- Nhận xét nhãn: Hai box người tách riêng: id 3 là 53×152 px, visibility 1,000; id 29 là 40×92 px, visibility 0,999. Giữ cả hai cùng bus 0,980. Người phụ tuy xa và gần mép ảnh vẫn đủ lớn, không nên bỏ chỉ vì không phải nhân vật chính.
- Cần cải thiện kịch bản: Giữ người vỉa hè làm ngữ cảnh, thay đổi vị trí người phụ để có cả mẫu khuất một phần và không khuất. Thêm xe con nhìn thấy, đa dạng dáng người chính và tạo mưa quan sát được dưới ánh đèn thay vì chỉ dựa vào phản sáng.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Xe buýt nằm ngang giao lộ, người ở trước bánh sau, nền có cột đèn và đèn tín hiệu. Người và xe là hai đối tượng nổi bật duy nhất; bố cục tiếp tục lặp lại phần lớn lô. Trời tối và mặt đường có vùng sáng, nhưng tín hiệu mưa không rõ, xe buýt trông chưa đặt tự nhiên trên nền.
- Nhận xét nhãn: Bus visibility 0,982 và người 1,000 với box 40×131 px; giữ cả hai, box/mask theo phần nhìn thấy. Box người nằm chồng hình xe không có nghĩa người bị xe che. Không thấy xe con đủ rõ bị bỏ sót trên overlay.
- Cần cải thiện kịch bản: Giảm số mẫu người trước bánh sau, thêm quỹ đạo đi từ vùng khuất ở đầu bus ra vạch qua đường. Bổ sung xe con trong tầm camera, đổi seed/nền cảnh giữa các lần chạy và kiểm tra độ cao xe trước capture.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Xe buýt nằm ngang sát tường đá bên phải; người ở gần bánh trước, phía sau bus có một dải xe con lộ dưới gầm theo hình chiếu. Tường có một mảng sáng mạnh, đường có phản chiếu nhưng ít tín hiệu mưa; chưa xác nhận được nguồn sáng của mảng tường chỉ từ RGB. Bố cục phù hợp chắn đường, người hiện gần trọn và chưa thể hiện giai đoạn mới lộ một phần.
- Nhận xét nhãn: Giữ bus visibility 0,985 và người 1,000; box người 38×117 px đủ lớn. Xe id 2 chỉ 81×11 px, visibility 0,094, nên lọc khỏi tập chuẩn hoặc đưa vào danh sách rà ca che nặng. Không vẽ box toàn chiếc xe con sau bus khi chỉ thấy dải nhỏ.
- Cần cải thiện kịch bản: Đổi vị trí tương đối của xe con và bus để phần xe con lộ ra đủ nhận diện, thay vì chỉ một dải dưới gầm trên ảnh. Thêm frame người còn sau đầu xe; thử điều chỉnh exposure và bố trí nguồn sáng để giảm chênh sáng, kiểm tra mức thể hiện của mưa ở vùng đường sáng.

## Tổng kết cả lô

### Kết quả đối chiếu dữ liệu

- Đủ 30 ảnh 960×540 và nhãn của ba lớp `person`, `car`, `bus`. Kiểm tra bằng pixel cho thấy `bbox_xywh`, `visible_pixels` và lớp semantic khớp mask instance ở cả 30 ảnh. Đây là kiểm tra tính nhất quán giữa các file, không phải xác nhận độc lập mọi biên nhãn đều đúng theo nội dung RGB. Số visibility được đối chiếu với `objects.json`, không tính lại từ diện tích toàn vật chưa được cung cấp trong bộ review.
- Có 30 instance `bus`, 32 instance `person` và 14 instance `car` có pixel nhìn thấy, tính trên toàn bộ 30 frame, không phải số actor duy nhất của mô phỏng. Hai ảnh có thêm người ngoài id 3 là `8a6f0943.png` và `e04b23dc.png`.
- Người chính id 3 có visibility 0,999–1,000 ở cả 30 ảnh; phù hợp việc người đã hiện phía trước bus, nhưng lô thiếu đa dạng mức che khuất trong các người nhìn thấy. Bus có visibility 0,660–0,989; ảnh 22, 24 và 27 có cột che rõ, còn ảnh 02 có cây chồng vùng xe và cần kiểm tra quan hệ bus–cây trong scene.
- Trong 14 box xe con nhìn thấy, 8 box có ít nhất một cạnh dưới 20 px. Ví dụ cực nhỏ là 6×2 px (`a3cc7d29.png`), 3×3 px (`cac46a37.png`), 9×4 px (`d5f2d73a.png`). Cần kết hợp kích thước với visibility; xe 9×4 px vẫn có visibility 1,000.
- Metadata còn có 308 bản ghi car và 149 bản ghi person không có pixel nhìn thấy, bbox null và visibility 0. Không tính các bản ghi đó là mẫu box dùng được; không thể xác định từ đây actor ở sau bus, khuất bởi vật khác hay ngoài khung, cũng không kết luận là thiếu nhãn. Các số đếm cộng theo frame không cho biết số actor duy nhất hoặc tổng mật độ tối đa 40 xe/20 người trên bản đồ.

### 3 vấn đề lặp lại nhiều nhất

1. **Thiếu đa dạng về nhân vật và mức che người nhìn thấy.** Cùng loại xe buýt trắng xanh và người chính trang phục tương tự lặp lại; người thường hiện trước phần giữa/bánh sau hoặc gần trọn ở đầu xe theo hình chiếu. Ảnh 01, 06, 17, 23, 29 minh họa rõ mẫu dễ này. Những frame đó không tự động sai S-01, nhưng chưa bao phủ giai đoạn người chỉ mới lộ một phần từ vùng khuất.
2. **Mưa và tính chân thực vật lý chưa thuyết phục.** Nhiều ảnh có trời tối và đường phản sáng nhưng không thấy rõ mưa đang rơi; ảnh dưới mái cầu như 08, 20, 22, 24 càng khó kiểm chứng thời tiết. Bánh xe buýt ở nhiều frame, chẳng hạn 01, 05, 11, 18, 26, trông tách mặt đường; cần kiểm tra transform, vật lý và bóng tiếp xúc trước khi coi là dữ liệu chân thực.
3. **Ít mẫu xe con có ích, chênh sáng lớn ở một số nền lặp.** Phần lớn ảnh tập trung bus/person, nhiều xe con chỉ còn dải nhỏ dưới gầm và cần lọc. Ảnh 24, 27 có người rất tối dù visibility hình học bằng 1; ảnh 08, 22, 30 có tường sáng cạnh vùng tối. Các biến thể này có giá trị làm ca khó nhưng không nên chiếm toàn bộ lô.

### Tình huống còn thiếu

- Các mẫu nhìn thấy một phần người ở mép bus, từ chỉ lộ đầu đến nửa thân rồi gần trọn; đặc biệt chưa có người phụ lộ một phần từ sau bus để đánh giá trực quan. Cần chuỗi frame trước/trong/sau lúc đi ra khỏi vùng khuất; không suy rằng không có người phụ bị che hoàn toàn chỉ vì họ không hiện trên RGB.
- Trẻ em, người cao tuổi, dáng người và trang phục khác, người mang đồ hoặc áo mưa; cần đa dạng cả tỷ lệ hình chiếu và tư thế nhìn nghiêng/chính diện.
- Mưa thể hiện rõ ở vùng có đèn, mức mưa khác nhau, sương hoặc ngược sáng; kết hợp vùng ngoài trời và cửa hầm thay vì chỉ dựa vào đường bóng.
- Xe con nhìn thấy đủ lớn ở nhiều vị trí, mật độ giao thông quan sát được đa dạng, ngõ hẹp và dấu hiệu bối cảnh Việt Nam. Các nhu cầu này là cơ sở chọn đủ G1–G5 cho phần ảnh AI.

### Đề xuất kịch bản cho lần chạy sau

1. **Kiểm tra scene trước capture:** giữ một lượt chạy S-01 gốc để đối chứng; đặt bus theo mặt đường, bật/kiểm tra vật lý và va chạm, chờ ổn định rồi xem RGB xác nhận bánh tiếp xúc nền. Lưu transform, thời tiết và thời điểm chụp để phân biệt giá trị yêu cầu với giá trị thực áp dụng.
2. **Chủ động tạo che khuất:** cho người đi theo waypoint từ phía sau/đầu bus ra đường, lấy frame theo visibility mục tiêu khoảng 0,1–0,3; 0,3–0,7; trên 0,7. Giữ một phần ảnh người hiện đầy đủ làm đối chứng, không để 30/30 ảnh đều gần 1,0. Kiểm tra quỹ đạo theo chuỗi frame thay vì suy từ ảnh tĩnh.
3. **Chạy các biến thể có ghi cấu hình:** dùng khoảng cách camera–bus 8/12/18 m, góc bus 75°/90°/105° so với hướng camera; thử mưa 20/42/70 và mặt trời −4°/−8°/−12°. Các giá trị này là đề xuất cho các lượt riêng, không phải thông số đã đo trong lô. Rà trực quan hiệu ứng mưa, exposure và phản chiếu sau mỗi lượt.
4. **Tăng đa dạng:** đổi blueprint người, thêm người phụ sau bus, đưa xe con vào vùng camera với box đủ lớn; đổi seed và tuyến đường. Phân bổ thêm cảnh giao thông đông, ngõ hẹp, sương/ngược sáng và bối cảnh Việt Nam cho phần ảnh AI.
5. **Lọc và giữ ca khó có chủ đích:** loại khỏi tập box thông thường các mảnh quá nhỏ hoặc gần như không nhìn thấy; giữ riêng những mẫu che vừa còn nhận diện được và một tỷ lệ ảnh thiếu sáng. Ghi ngưỡng, lý do và số lượng theo từng lớp; không sửa box nhìn thấy thành box ước lượng toàn vật. Chia train/validation theo lượt chạy hoặc scene khi sử dụng về sau để hạn chế các frame tương tự nằm ở hai tập.
