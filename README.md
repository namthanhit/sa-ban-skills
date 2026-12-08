# Dựng sa bàn Blender

Skill cho Codex để dựng và chỉnh cảnh 3D bán hiện thực trong Blender. Skill dùng ảnh và tư liệu lịch sử để xác định hình dáng, tỷ lệ và thời điểm của địa điểm. Khi thiếu dữ liệu và phiên có tìm kiếm web, skill hướng dẫn tìm nguồn rồi ghi rõ phần nào là ước định trước khi dựng khối thô.

## Cài vào project

Yêu cầu Node.js từ 22.20, Git và quyền đọc repo này trên GitHub. Với repo riêng tư, dùng thông tin xác thực GitHub đã cấu hình trên máy.

Mở terminal tại thư mục gốc của project muốn dùng skill rồi chạy:

```bash
DISABLE_TELEMETRY=1 npx skills add namthanhit/sa-ban-skills --skill dung-sa-ban-blender -a codex -y
```

Mở Codex trong project đó. Gọi `$dung-sa-ban-blender` trong prompt. Cài đặt theo project nên mỗi project có thể dùng phiên bản riêng. Chạy lại lệnh cài khi cần lấy bản mới.

## Giao việc

> Dùng $dung-sa-ban-blender để dựng cầu Mường Thanh vào năm 1954. Tìm thêm tư liệu nếu thiếu ảnh. Cho mình góc toàn cảnh và góc sát mặt ván. Giao file .blend chỉnh sửa được.

Nếu có ảnh, ghi ảnh nào dùng để so bố cục hay đọc vật liệu. Nếu cần hiển thị trên web, ghi thêm đường dẫn project Three.js và thao tác người xem phải thực hiện được.

## Nội dung

- [Quy trình dựng cảnh](skills/dung-sa-ban-blender/SKILL.md) đi từ brief, tra cứu tư liệu, dựng khối thô đến kiểm render.
- [Tài liệu dựng hình](skills/dung-sa-ban-blender/references/dung-hinh.md) gồm mẫu A1, sân bay và chuyển động để đối chiếu.
- [Hướng dẫn tích hợp Three.js](skills/dung-sa-ban-blender/references/dua-len-web.md) mô tả định dạng asset và cách kiểm trình xem.
- [Script kiểm cảnh](skills/dung-sa-ban-blender/scripts/kiem_canh.py) chạy bằng Blender để kiểm camera, mesh và ảnh tham chiếu.

Dùng môi trường có Blender để tạo và kiểm file `.blend`. Cảnh có chuyển động dùng tư liệu mẫu kèm [ghi công cho mesh gốc](skills/dung-sa-ban-blender/assets/hauling-base-mesh.txt).

[Tài liệu CLI skills](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
