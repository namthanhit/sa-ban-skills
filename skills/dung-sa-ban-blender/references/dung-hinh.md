# Đọc ảnh, dựng hình và kiểm ở ba cự ly

## 2. Đọc ảnh thành quyết định dựng hình

Đặt tên cho ảnh theo vai trò. Ảnh tư liệu cùng thời dùng để chọn chi tiết xuất hiện. Ảnh di tích hiện nay giúp đọc dáng đồi hoặc tương quan lớn. Ảnh vật liệu và khung hình phim/game giúp định hướng cách thể hiện. Với chi tiết lịch sử quan trọng, lưu tên nguồn, đường dẫn hoặc tên ảnh, ngày/giai đoạn nếu biết và điều nguồn đó thực sự cho thấy.

Trước khi viết script, lập một bảng ngắn như ví dụ dưới. Đây là **ví dụ giả định về một bến gỗ ven suối**, để team thấy cách giải một địa điểm mới.

| Quan sát hoặc khoảng trống | Quyết định trong Blender | Cách đối chiếu |
|---|---|---|
| Ảnh A nhìn xiên, đường bờ tạo một khúc gấp. Mép sàn gỗ che một phần mặt nước. | Dựng bờ, mặt nước và sàn bằng ba khối đơn giản. Đặt camera cùng phía với A. | So vị trí khúc gấp, đường mép sàn và dải nước còn lộ ở hai bên. |
| Ảnh B chụp gần một đầu ván sứt, thấy thớ gỗ dọc. | Cắt khuyết silhouette ở đầu ván này. Cho thớ chạy theo chiều dài từng ván. | Ở góc cận phải thấy cả vết sứt lẫn hướng thớ. |
| Không thấy phía sau bờ và chưa có số đo chiều dài sàn. | Giữ hậu cảnh đơn giản. Đặt chiều dài sàn thành tham số và ghi “ước định theo phối cảnh”. | Khi đổi chiều dài, kiểm lại điểm đầu, điểm cuối và tỷ lệ với người. |

Nếu ảnh hiện nay và ảnh cùng thời khác nhau, chọn **thời điểm trước** rồi mới chọn vật thể. Ví dụ, nếu brief của A1 yêu cầu cảnh trước khi hố lớn hình thành, dựng đường sườn liên tục qua vị trí đó. Lối lát, biển di tích và cây trang trí hiện nay chỉ xuất hiện khi brief chọn giai đoạn có chúng. Ảnh đen trắng có thể cho biết sáng tối và độ bóng tương đối; màu đất cụ thể vẫn là quyết định phục dựng.

## 3. Phong cách và mức chi tiết

Mẫu A1 phù hợp để học cách chia lớp đất và đặt camera sát địa hình. Mẫu sân bay phù hợp để học cách dùng một hình tuyến dài và nhịp bề mặt để nhận diện địa điểm. Cảnh kéo pháo cho thấy tỷ lệ người, vật và dốc khi cùng xuất hiện trong một khung hình.

| Mở mẫu đi kèm | Hãy quan sát | Mang sang cảnh mới |
|---|---|---|
| [A1 · chiến hào](../assets/a1-preview-10.jpg) | Mắt đọc được mép trên, vách và đáy qua hình khối và vùng khuất sáng. | Tạo khoảng trống thật cho chỗ lõm. Khi đổi góc, phần nhìn thấy của đáy phải thay đổi. |
| [A1 · mái tôn](../assets/a1-preview-04.jpg) | Nhịp tấm lợp, đường viền và bóng phía dưới làm rõ độ dày. | Dựng bằng mesh các chi tiết làm đổi đường viền hoặc đổ bóng rõ ở góc cận. |
| [Mường Thanh · đường băng](../assets/airfield-preview-03.jpg) | Dải bề mặt dài dẫn mắt qua cảnh và cho thấy quy mô. | Chọn đường nét riêng của địa điểm trước khi rải đồ nhỏ. |
| [Kéo pháo · đoạn phim Blender](../assets/hauling-motion.mp4) | Xem một lần ở tốc độ thật, sau đó dừng ở lúc nhấc chân và lúc bánh bắt đầu lăn. | Kiểm tra tiếp xúc, độ trễ và chuyển trọng lượng. Dùng khi cảnh cần người chuyển động. |

Các mẫu trên là sản phẩm của dự án để đối chiếu mỹ thuật. Ghi nhận nguồn mesh người đi cùng [đoạn phim mẫu](../assets/hauling-base-mesh.txt).

**Góc rộng.** Mỗi địa điểm cần một đặc điểm đọc được ngay ở kích thước màn hình web. Ở A1 có mặt đồi bị xẻ; ở sân bay là trục đường băng; ở bến gỗ giả định là chỗ sàn nhô ra ở khúc gấp của bờ. Nếu tắt nhãn mà hai cảnh vẫn trông giống nhau, sửa dáng địa hình, bố cục hoặc điểm nhìn đầu tiên.

**Góc ngang tầm người.** Cho người xem một mốc tỷ lệ dễ hiểu như một người, cửa vào hoặc mặt ván. Đặt các chi tiết theo dấu vết sử dụng. Đất có thể mịn và nén ở chỗ đặt chân, vỡ vụn ở mép và sẫm hơn ở chỗ trũng. Chỉ dùng dấu ẩm, cỏ, khói hoặc đổ nát khi hợp với địa điểm và thời điểm. Với mặt đất chiến sự trơ, để lộ đất trộn sỏi và mảnh vụn theo cụm. Giữ những khoảng trống để mắt đọc được hình lớn.

**Góc cận.** Chọn một vật người xem sẽ tiến sát. Tạo hình thật cho mép ván vỡ, cạnh tôn cong hoặc đất sụt. Dùng bản đồ màu, độ nhám và normal cho thớ gỗ, hạt đất và vết xước nhỏ. Để lại vài mặt nguyên bên cạnh phần hao mòn. Nếu tất cả các mặt đều nứt hoặc bẩn như nhau, người xem khó nhận ra lịch sử sử dụng của vật.

**Ánh sáng.** Chọn hướng sáng làm nổi độ dốc và vật chính. Bắt đầu bằng một nguồn sáng chính xiên, ánh môi trường vừa đủ đọc mặt khuất và một camera có tiền cảnh, chủ thể, hậu cảnh. Khóa camera và phơi sáng trước khi chỉnh màu. So đất vùng chi tiết với đất quanh sa bàn dưới cùng ánh sáng. Giữ được sắc độ trong bóng mái và trên đất sáng trước khi thêm sương hay khói.

## 4. Quy trình dựng và các điểm tự kiểm

| Bước | Làm gì | Chỉ chuyển bước sau khi kiểm tra |
|---|---|---|
| 1. Chốt cảnh | Viết một câu về địa điểm, thời điểm, chủ thể và thao tác người xem. Chọn ảnh chuẩn hình dáng và mẫu chuẩn chất lượng. | Câu mô tả giải thích được vì sao địa điểm này có bố cục riêng. |
| 2. Dựng khối thô | Dựng mặt đất, các khối chính, một mốc tỷ lệ và camera so ảnh. Chỉ định gốc local, hướng lên dốc hoặc hướng bắc nếu biết, đơn vị và điểm đặt lên sa bàn. | Chồng ảnh render thô lên ảnh tham chiếu bán trong suốt. So đường chân trời, đường bao, vật nào che vật nào. Kiểm thêm góc bên để phát hiện các khối bị ép phẳng. |
| 3. Làm địa hình và chỗ tiếp giáp | Tạo tiết diện đỉnh, sườn, chân dốc và chỗ bị cắt. Tăng mật độ lưới nơi đường viền đổi nhanh. Khi có nền DEM, lấy mẫu cao độ ở biên mảnh và hòa dần từ đất dựng tay ra nền. | Xoay ngang và đi qua ranh giới. Kiểm khe hở, đường viền vuông, hai mặt đất nhấp nháy và chênh màu. |
| 4. Dựng vật chính rồi đến đạo cụ phụ | Dựng đúng hình bao và bề dày của vật chính. Thêm giá đỡ, phần tiếp đất và bóng tiếp xúc. Rải vật nhỏ theo cụm có nguyên do. Dùng mesh dùng chung hoặc instance cho vật lặp. | Tắt các vật rải và hiệu ứng. Cảnh vẫn phải nhận ra được. Bật lại và kiểm vật nổi, xuyên nhau hoặc lặp theo lưới. |
| 5. Làm vật liệu | Tách đất, gỗ, vải, kim loại và phần bị bám bùn. Đặt tỉ lệ vân theo kích thước vật. Gán ảnh màu ở sRGB, normal/roughness ở Non-Color. Bake phần shader thủ tục cần mang sang web. | So cùng một vùng trong Blender và trình xem. Đất giữ hạt ở cự ly gần, tôn và bùn phản sáng khác nhau, mặt đứng không bị kéo vân. |
| 6. Camera và chuyển động | Lưu góc nhận diện, góc ngang tầm người và góc cận có mục đích. Nếu có người chuyển động, dùng mục 5 bên dưới. | Mở cảnh từ đúng camera mặc định. Người xem nhìn thấy chủ thể trước khi phải xoay. |
| 7. Xuất và thử từ đầu | Lưu file nguồn, đóng/mở lại, xuất asset chạy web, nạp lại bằng loader của dự án. Bấm địa điểm từ toàn cảnh, đổi góc, quay lại rồi vào lần nữa. | Kiểm cả bản web đã triển khai nếu yêu cầu site. Ghi rõ đường nào đã chạy trên máy thật, đường nào mới kiểm tra dữ liệu. |

Trong Blender, đặt tên collection theo phần có thể chỉnh độc lập, chẳng hạn `Terrain`, `Structures`, `Props`, `People`, `Cameras`. Với script sinh cảnh, gom các tham số ảnh hưởng bố cục lên đầu file, cố định seed cho phần rải vật và lưu vào đường dẫn tính từ thư mục dự án. Một thành viên khác phải có thể sửa độ dài bến hoặc đổi vật liệu rồi dựng lại đúng cảnh.

**Tỷ lệ của dự án.** Lòng chảo ở chế độ tổng quan dùng hệ số nhấn cao độ **2,2** trong phiên bản tham chiếu. Cảnh cận giữ tỷ lệ tự nhiên giữa chiều ngang và chiều cao; thu phóng bằng camera. Với địa điểm chưa có kích thước đo thật, dùng tỷ lệ nhất quán và đánh dấu kích thước ước tính. Tại điểm nối, kiểm một mốc chung trong cả hai hệ tọa độ để tránh xoay sai hướng hoặc nhân cao độ hai lần.

## 5. Khi cảnh có người hoặc vật chuyển động

1. **Bắt đầu từ tư thế tĩnh.** Dùng người có rig và quần áo đã thử ở tư thế gập. Đặt người cạnh đạo cụ để kiểm tay với tới, gối còn có thể gập, cổ áo và cổ tay khớp. Kiểm cả phía sau vai và khuỷu tay.
2. **Đặt mốc tiếp xúc.** Xác định lúc bàn chân bắt đầu chịu lực, nhấc lên và chạm đất lại. Giữ chân trụ tại một điểm trong tọa độ thế giới trong khoảng chịu lực. Với bàn tay nắm vật, lưu điểm nắm trong hệ tọa độ của vật để tay bám theo khi vật di chuyển.
3. **Cho trọng lượng đi trước bước.** Hông dịch về phía chân trụ, đầu gối chùng, thân nghiêng rồi chân kia mới rời đất. Nếu vật nặng, cho người dồn sức một nhịp trước khi vật dịch chuyển. Bánh quay theo quãng đường và bán kính. Các nhân vật có thể cùng nhịp làm việc nhưng khác nhẹ thời điểm đặt chân, biên độ và dáng ban đầu.
4. **Giữ chiều dài xương.** Giải cặp đùi–cẳng chân hoặc cánh tay–cẳng tay bằng IK hai khớp, với hướng gập gối/khuỷu ổn định. Nếu đích vượt tầm, sửa bước, hạ hông hoặc đổi vị trí đứng. Không tăng scale của chi để tay chạm đích.
5. **Nghiệm thu chuyển động.** Xem tốc độ thường, xem chậm và dừng ở ba mốc tiếp xúc. So cổ tay với điểm nắm, đế giày với mặt đường, đầu gối với hướng mũi chân. Sau khi export, lấy cùng nhân vật, xương và thời điểm ở Blender và Three.js, đổi về cùng hệ tọa độ rồi so vị trí. Kiểm thêm bề mặt vai, háng, cổ tay vì đúng vị trí xương vẫn có thể sai trọng số của áo.

Cảnh kéo pháo mẫu dùng 12 rig và đoạn diễn 8 giây. Đây là một bài mẫu để đối chiếu; cảnh gánh hàng, đi bộ hoặc đứng nghỉ nên có số người và nhịp diễn riêng.
