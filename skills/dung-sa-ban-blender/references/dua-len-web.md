# Từ file Blender đến điểm xem trên sa bàn

Lấy một địa điểm đã chạy trên đúng phiên bản repo làm mẫu. Tìm ID trong danh mục, nút, loader, nơi đặt mô hình, camera và màn hình dự phòng. Nếu dự án dùng cấu trúc khác, lần theo một điểm thật từ thao tác bấm đến tài nguyên được nạp.

| Phần | Điểm đối chiếu trong dự án Điện Biên Phủ | Kiểm trên bản đang dựng |
|---|---|---|
| Nguồn chỉnh sửa | Cảnh cầu dùng art/cau-muong-thanh/build.py và .blend bên cạnh khi phiên bản có cảnh cầu. | Mở lại .blend. So góc mặc định với render tham chiếu. Dựng lại từ đường dẫn dự án để bắt lỗi phụ thuộc máy cá nhân. |
| Phần chọn địa điểm | src/destinations.js, src/place-catalog.js, public/models/places.json và index.html | Dùng cùng ID cho nút, điểm trên bản đồ và danh mục. Giữ mốc địa lý hiện có khi thay mô hình. |
| Mô hình và vị trí | src/webgl/models.js, src/webgl/viewer.js | Đối chiếu nội dung file với loader. Ví dụ muong-thanh-bridge.bin chứa GLB nén gzip. Đổi trục và scale theo loader đúng một lần. Kiểm một mốc mặt đất và một mốc trên vật thể. |
| Góc, thông tin, chế độ dự phòng | src/assets.js, src/preview-viewer.js, src/viewer-ui.js và public/models/object-info.json | File views.bin của cầu mở đầu bằng độ dài JSON 4 byte little-endian, sau đó là manifest và các ảnh WebP. Kiểm khóa camera khớp manifest, nút và tên camera xuất. Gắn thông tin vật thể vào đúng nhóm mesh nếu brief yêu cầu. |

Chạy build bằng lệnh trong package.json. Bắt đầu thử ở toàn cảnh. Bấm điểm và xác nhận vật đặc trưng xuất hiện. Đổi góc, xoay để lộ một mặt trước đó bị khuất, phóng gần và kiểm đường ghép nền. Về toàn cảnh, xem nền và các mốc khác có hiện lại, sau đó vào cảnh lần hai. Thử lại trên site đích nếu có yêu cầu triển khai. Nếu chỉ xem được ảnh dự phòng, kiểm từng ảnh, ghi riêng tình trạng WebGL.

**Nếu đất lên web trắng:** khóa cùng camera ở Blender và viewer. Kiểm ảnh màu có được đóng gói và gán vào baseColor, mesh có UV hoặc COLOR_0 theo shader, ảnh dữ liệu dùng đúng không gian màu. So lại với ánh sáng và tone mapping của web. Thay từng yếu tố rồi so cùng vùng đất để biết lỗi xuất hiện ở đâu.

**Nếu quanh mô hình xấu:** hạ camera ngang tầm người để thấy mép tile. So cao độ, pháp tuyến, màu đất và mật độ vật thể hai phía. Với sông hoặc mặt lõm, kiểm lưới nền tổng quan có che phần lòng sông khi xem gần. Nếu ẩn nền tổng quan trong cảnh cận, khôi phục khi người xem thoát.
