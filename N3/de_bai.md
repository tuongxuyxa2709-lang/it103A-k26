## N3. Viết lại ưu tiên điện thoại trước cho vườn ươm cây

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: desktop-first và mobile-first, quy tắc gốc cho điện thoại, `min-width` từ nhỏ đến lớn (Lesson 03)

**Bối cảnh.** Vườn ươm Mầm Xanh có tệp CSS viết ưu tiên máy tính trước: quy tắc gốc cho màn hình rộng, hai khối `max-width` sửa lại cho màn hình hẹp. Trang hiện đúng, nhưng người bảo trì muốn mọi trang của vườn cùng một hướng viết như các trang mới.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N3, 390 px](mau/mau_390.png)

Ở máy tính bảng (768 px):

![Giao diện mẫu N3, 768 px](mau/mau_768.png)

Ở máy tính (1280 px):

![Giao diện mẫu N3, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Viết lại `css/style.css` theo hướng ưu tiên điện thoại trước, giữ nguyên hình ở mọi bề rộng:

| Ràng buộc | Cần có |
|---|---|
| Quy tắc gốc | Bản cho điện thoại: phần đầu trang xếp dọc, thẻ cây `flex-basis: 100%` |
| Khối truy vấn | Chỉ `min-width: 768px` rồi `min-width: 1024px`; không còn `max-width` |
| Hình | Thẻ cây 1, 2, 4, 4 thẻ mỗi dòng ở 390, 768, 1024, 1280 px, kích thước như tệp cũ |

Tệp phát: `N3.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa và `tra_loi.md` ghi: (1) số quy tắc đặt `flex-basis` khớp một thẻ cây ở 390 px và 1280 px, trước và sau khi viết lại (ngăn Styles); (2) chiều cao phần đầu trang và bề rộng thẻ ở bốn bề rộng, trước và sau. Đối chiếu: phần đầu trang cao 112 px ở 390 px, 70.4 px từ 768 px; thẻ rộng 358, 353.3, 228.2, 287 px.

**Tự kiểm.** Trong thư mục `N3`, chạy `python kiem_tra.py`.
