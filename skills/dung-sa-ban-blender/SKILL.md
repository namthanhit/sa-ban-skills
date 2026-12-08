---
name: dung-sa-ban-blender
description: Dựng hoặc chỉnh sa bàn 3D bán hiện thực trong Blender từ ảnh, mô tả hoặc tư liệu lịch sử. Dùng cho địa điểm mới, cảnh bị trắng hoặc thiếu chiều sâu, cảnh có người chuyển động và tích hợp điểm xem chi tiết vào sa bàn Three.js của dự án Điện Biên Phủ.
---

# Dựng sa bàn Blender từ ảnh

Dựng để người xem nhận ra địa điểm khi ẩn nhãn và có thứ đáng xem khi lại gần. Lấy tỷ lệ, cách ánh sáng chạm vật và mật độ chi tiết từ cảnh mẫu. Chọn hình dáng, màu địa phương, hoạt động và thời điểm riêng cho địa điểm mới.

1. **Xác định việc cần giao.** Đọc brief, ảnh, file nguồn và quy ước đang có trong dự án. Chốt trong vài dòng tên, thời điểm, chủ thể, góc dùng để so ảnh, hành động người xem và đầu ra (.blend, cập nhật web, hoặc cả hai). Nếu đang chỉnh cảnh, mở bản hiện có, giữ góc chụp trước khi sửa. Dùng bản làm việc riêng. Khi thiếu repo, vẫn làm phần Blender nếu đủ đầu vào. Khi thiếu Blender, giao script tái dựng và ghi rõ phần chưa chạy.
2. **Đọc ảnh và ghi căn cứ.** Mỗi quyết định quan trọng ghi nguồn, điều nhìn thấy, điều suy ra, cách kiểm. Khi thiếu ảnh, chỉ có ảnh hiện trạng hoặc còn thiếu dữ liệu quyết định hình dáng, kích thước hay thời điểm của địa điểm có thật, chủ động tra cứu trước khi dựng khối thô. Dùng tên địa điểm, tên cũ hoặc tên tiếng Pháp nếu có, địa danh lân cận và năm để tìm cả ảnh lẫn tài liệu. Mở trang gốc, xem ảnh và chú thích, kiểm địa điểm và ngày chụp. Ưu tiên kho lưu trữ, bảo tàng, hồ sơ di tích và bản đồ cùng thời. Với mỗi nguồn dùng để dựng, lưu đường dẫn và ghi cụ thể chi tiết nó xác nhận. Nếu nguồn mâu thuẫn về hình dáng hoặc tỷ lệ, đối chiếu thêm nguồn độc lập. Dừng khi đủ căn cứ cho khối chính, mốc tỷ lệ và góc nhìn. Nếu người dùng yêu cầu chỉ dùng ảnh đính kèm, tôn trọng giới hạn đó. Nếu phiên thiếu công cụ tìm kiếm hoặc vẫn còn khoảng trống, tiếp tục phần có căn cứ, đánh dấu phần ước định và chỉ hỏi về dữ liệu làm thay đổi đáng kể cảnh dựng. Với cảnh hư cấu, dùng ảnh tương tự để tham khảo vật liệu hay kết cấu và ghi rõ vai trò của ảnh. Phân biệt chi tiết còn lại sau trùng tu. Một ảnh chỉ cho một phối cảnh. Giữ phần khuất dễ sửa và ghi ước định nếu thiếu căn cứ. Dùng bảng mẫu ở [hướng dẫn dựng hình](references/dung-hinh.md).
3. **Chọn mẫu và khóa hình lớn.** Mở ít nhất một ảnh mẫu phù hợp trong hướng dẫn dựng hình. Chọn một đặc điểm nhận diện, một mốc tỷ lệ và một chi tiết cận. Đặt camera so ảnh, dựng khối thô, đối chiếu đường bao, điểm tiếp xúc và những phần che nhau. Nếu hình lớn lệch, sửa khối hoặc camera ngay. Ghi mốc local và quy ước trục. Cảnh cận dùng tỷ lệ các chiều tự nhiên, phóng gần bằng camera.
4. **Dựng bằng Blender.** Dựng địa hình và các phần có tải trọng hoặc chiều dày trước. Giữ mesh cho phần đổi đường viền hoặc đổ bóng thấy rõ. Dùng texture cho hạt bề mặt. Giữ ánh sáng xiên, bóng đọc được, nền ít bão hòa và độ tương phản tập trung ở chủ thể. Kiểm hướng vân, tỷ lệ vân và tiếp xúc ở tầm mắt. Đọc phần chuyển động trong hướng dẫn dựng hình khi có người hoặc vật di chuyển. Giữ collection theo phần có thể sửa độc lập. Với cảnh sinh bằng Python, dùng seed cố định và đường dẫn tương đối theo dự án.
5. **Nghiệm thu Blender.** Chạy script dựng nếu có, lưu .blend rồi mở lại file đã ghi. Chạy kiểm tra cơ bản bên dưới. Render và nhìn trực tiếp góc rộng, tầm mắt, cận. Ở góc rộng thu nhỏ ảnh và ẩn nhãn để kiểm hình nhận diện. Ở tầm mắt tìm vật nổi, bờ cắt vuông và chỗ sai tỷ lệ. Ở cận soi mối nối và hướng vân. Nếu phát hiện lỗi, sửa và chụp lại cùng góc. Giữ ảnh so trong lúc làm, chỉ xuất ảnh rời khi brief cần.
6. **Tích hợp nếu brief cần web.** Đọc [quy trình Three.js](references/dua-len-web.md). Lần từ điểm bấm tới loader và cảnh đích. Kiểm vòng vào, đổi góc, về toàn cảnh rồi vào lại. Mở bản site đã triển khai khi user yêu cầu site. Chỉ đưa thay đổi lên GitHub khi có yêu cầu.
7. **Bàn giao.** Đưa đúng file hoặc link, nói rõ chi tiết nào có tư liệu, phần nào ước định và hai hoặc ba phép kiểm đã thực hiện. Nêu riêng kết quả mở Blender, hình render, WebGL và chế độ ảnh dự phòng theo những gì thực sự đã kiểm. Nếu thiếu khả năng chạy một bước, chỉ ra giới hạn đó.

## Kiểm file nguồn

Đặt SKILL_DIR là đường dẫn tuyệt đối tới thư mục chứa tài liệu này. Chạy trên file đích đã lưu.

```sh
blender --background --disable-autoexec "/path/to/scene.blend" --python-exit-code 2 --python "$SKILL_DIR/scripts/kiem_canh.py"
```

Script kiểm camera mặc định, hình học và các ảnh FILE được tham chiếu từ node trong vật liệu hoặc World. Đọc cả cảnh báo về ảnh ngoài và kiểu nguồn cần kiểm thêm. Quan sát màu, tỷ lệ và tiếp xúc bằng render. Dùng [ba brief và tiêu chí đối chiếu](references/thu-skill.md) khi nhận một loại địa điểm mới.
