## N2. Hai điểm ngắt cho phần đầu trang của nhà thi đấu cầu lông

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: hai khối `min-width` 768 px và 1024 px, thứ tự khối, điểm ngắt theo nội dung (Lesson 02)

**Bối cảnh.** Nhà thi đấu cầu lông Lông Vũ đã có phần đầu trang cho điện thoại: tên, ô tìm sân giãn hết dòng, bốn liên kết dàn đều. Trên màn hình rộng, ba khối nên nằm một hàng và liên kết thưa dần theo bề rộng.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N2, 390 px](mau/mau_390.png)

Ở máy tính bảng (768 px):

![Giao diện mẫu N2, 768 px](mau/mau_768.png)

Ở máy tính (1280 px):

![Giao diện mẫu N2, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Thêm hai khối vào cuối `css/style.css`, không sửa quy tắc gốc:

| Khối | Bộ chọn | Hiển thị cần có |
|---|---|---|
| Từ 768 px | `.site-header` | Xếp hàng, hết chỗ thì xuống dòng, hai khối đầu cuối ra hai mép, cùng tâm dọc |
| Từ 768 px | `.site-nav ul` | Liên kết dồn về đầu dòng, cách nhau 1rem |
| Từ 1024 px | `.site-nav ul`, `h1` | Liên kết cách nhau 2rem; tiêu đề trang cỡ 2.25rem |

Tệp phát: `N2.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa và `tra_loi.md` ghi: (1) chiều cao phần đầu trang ở 390, 768, 1024, 1280 px; (2) bề rộng nhỏ nhất (từ 768 px, kéo dần bằng chế độ thiết bị) mà ba khối nằm gọn một hàng, và vì sao số đó khác 768. Đối chiếu: 168 px ở 390 px, 113.6 px ở 768 px, 72 px ở 1024 px.

**Tự kiểm.** Trong thư mục `N2`, chạy `python kiem_tra.py`.
