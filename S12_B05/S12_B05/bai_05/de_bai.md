# S12-B05 [Khá] Khối @media 1024 px và kiểm bốn bề rộng cho Góc Phím Chuột

- Mức độ: Khá (FAIR) · Thời gian dự kiến: 30 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: truy vấn phương tiện `min-width`, điểm ngắt 1024 px, khối nhỏ trước khối lớn; kích thước cơ sở phần trăm; hộp linh hoạt hai cột (Session 09 Lesson 03; Session 11 Lesson 02, 03); chế độ thiết bị, ngăn Styles, trình kiểm W3C (Session 01; Session 11 Lesson 02)

Tệp phát: `S12_B05.zip`, giải nén rồi mở thư mục `S12_B05/bai_05` (link tải gắn trên LMS)

## 1. Bối cảnh

Góc Phím Chuột là quầy phụ kiện máy tính của hai sinh viên ở ký túc xá khu B. Trang chủ đã đẹp trên điện thoại và máy tính bảng. Trên máy tính, phần đầu trang vẫn xếp dọc cao gần 321 px, khung lọc vẫn ẩn, lưới chỉ hai thẻ mỗi dòng. Việc của bạn: viết bản cho máy tính từ 1024 px, rồi kiểm cả trang ở bốn bề rộng trước khi bàn giao. Cửa hàng, sản phẩm, giá đều là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: trang đủ nội dung, tên lớp, thẻ viewport.
- `starter/css/style.css`: Bộ nhận diện, quy tắc gốc cho điện thoại và khối `@media (min-width: 768px)` (đệm, lưới hai cột). Giữ nguyên, viết tiếp ở cuối tệp.
- `starter/images/`: 8 ảnh sản phẩm.
- `starter/ket_qua_kiem.md`: phiếu ghi kết quả kiểm (bước 4, 5).
- `ban_giao_thiet_ke/thiet_ke.md`: bản bàn giao ba khung. Bài này dùng mục 6. Chỉ đọc.
- `kiem_tra.py`: script tự kiểm (cần thư mục `cong_cu` nằm cạnh `bai_05`).
- `mau/mau_390.png`, `mau/mau_768.png`, `mau/mau_1280.png`: ảnh mẫu cả trang.

## 3. Việc cần làm

Mục tiêu: từ 1024 px phần đầu trang một hàng (logo sát trái, giỏ hàng sát phải, menu ở giữa, ba khối căn giữa dọc), menu dàn ngang; khung lọc hiện bên trái rộng 220 px; mục sản phẩm lấp phần còn lại, lưới bốn thẻ mỗi dòng.

- **Đổi hướng, không viết lại.** Phần đầu trang và menu đã là hộp linh hoạt từ quy tắc gốc; khối 1024 chỉ đổi `flex-direction` sang `row` và thêm cách căn (`justify-content: space-between; align-items: center;`).
- **Hai cột của trang.** `.page-layout` thành hộp linh hoạt hai con: khung lọc `flex: 0 0 220px` (không giãn, không co, cơ sở 220 px) và mục sản phẩm `flex: 1`. `align-items: flex-start` để khung lọc chỉ cao theo nội dung của nó. Khung lọc hiện lại bằng `display: block` viết trong khối này.
- **Bốn thẻ mỗi dòng.** Cơ sở 20%: 4 x 20% + 3 x 16 px vừa lưới, 5 x 20% thì đã 100%.

1. Ở cuối tệp, **sau** khối 768, viết một dòng chú thích và khối `@media (min-width: 1024px)` chứa sáu quy tắc theo mục 6 của `thiet_ke.md`: `.site-header`, `.main-nav ul`, `.page-layout`, `.filter-panel`, `.products`, `.product-card`. Mỗi quy tắc chỉ ghi điều khác.
2. Chạy `python kiem_tra.py 5`, sửa tới khi mọi mục đạt. Ghi số mục đạt vào phiếu `starter/ket_qua_kiem.md`.
3. Gửi `index.html` tới trình kiểm W3C (`https://validator.w3.org/nu/`, chọn "file upload") và `css/style.css` tới trình kiểm CSS (`https://jigsaw.w3.org/css-validator/`, mục "by file upload"). Ghi vào phiếu.
4. Chế độ thiết bị ở 390, 768, 1024, 1280 px: chỉ **nhìn và đếm** (phần đầu trang xếp dọc hay một hàng, khung lọc ẩn hay hiện, số thẻ mỗi dòng). Chỉ ở 1024 px mới đo: rê chuột đọc bề rộng khung lọc và chiều cao nút Giỏ hàng. Rồi kéo tay cầm bên phải một lượt từ 320 px tới 1400 px: xem có thanh cuộn ngang không. Ghi vào phiếu.
5. Ở 1024 px chọn một thẻ, ngăn Styles: ghi dòng `flex-basis` nào đang thắng, nằm trong khối `@media` nào, dòng nào bị gạch.

## 4. Kết quả mong đợi

Số đo trên lời giải mẫu (trình duyệt nhân Chromium bản 157, chế độ thiết bị):

| Bề rộng | Phần đầu trang | Khung lọc | Thẻ mỗi dòng | Bề rộng thẻ |
|---|---|---|---|---|
| 390 px | 3 khối xếp dọc, cao 321 px | ẩn | 1 | 358 px |
| 768 px | 3 khối xếp dọc, cao 321 px | ẩn | 2 | 344 px |
| 1024 px | 1 hàng, cao 70,6 px | hiện, 220 px | 4 | 165 px |
| 1280 px | 1 hàng, cao 70,6 px | hiện, 220 px | 4 | 229 px |

| Việc kiểm | Kết quả của trang đạt |
|---|---|
| `python kiem_tra.py 5` | Mọi mục đạt |
| Trình kiểm W3C | HTML 0 lỗi, 0 cảnh báo; CSS 0 lỗi |
| 1024 px, phần đầu trang | Logo từ x = 32 đến 203, menu 339,7 đến 735,1, giỏ hàng 871,8 đến 992 (hai khoảng trống bên menu đều 136,7 px); khung lọc 220 x 520,9 px |
| Vùng chạm | Mọi liên kết menu, nút Giỏ hàng, nút Thêm vào giỏ cao 45,6 px ở cả bốn bề rộng |
| Quét 320 đến 1400 px | Không bề rộng nào có thanh cuộn ngang hay phần tử vượt mép phải |
| Ngăn Styles ở 1024 px | `flex-basis: 20%` trong khối `@media (min-width: 1024px)` thắng; `flex-basis: 40%` của khối 768 px bị gạch; phần cơ sở 100% của `flex: 1 1 100%` ở quy tắc gốc bị thay |

Ở điện thoại (390 px):

![Giao diện mẫu cả trang, 390 px](mau/mau_390.png)

Ở máy tính bảng (768 px):

![Giao diện mẫu cả trang, 768 px](mau/mau_768.png)

Ở máy tính (1280 px):

![Giao diện mẫu cả trang, 1280 px](mau/mau_1280.png)

## 5. Tự kiểm trước khi nộp

- `python kiem_tra.py 5` (bước 2), trình kiểm W3C (bước 3), chế độ thiết bị và quét bề rộng (bước 4).
- Phiếu `ket_qua_kiem.md` ghi số bạn đo thật, không chép bảng ở mục 4.

Cách mở Terminal để chạy script:

1. VS Code: File > Open Folder, chọn thư mục `bai_05`.
2. Chọn Terminal > New Terminal.
3. Gõ lệnh rồi Enter. Windows báo không có `python` thì thử `py kiem_tra.py 5`; macOS thử `python3 kiem_tra.py 5`.

Lỗi thường gặp:

- Viết khối 1024 trước khối 768: từ 1024 px khối viết sau (768) thắng, lưới vẫn hai cột. Script báo "Viết khối nhỏ trước, lớn sau".
- `flex-basis: 25%`: bốn thẻ 25% cộng ba khoảng cách quá dòng, lưới thành 3, 3, 2 thẻ. Quên đổi hướng `.main-nav ul`: menu vẫn xếp dọc bên trong phần đầu trang.
- Hiện khung lọc mà quên `flex: 0 0 220px`: khung lọc rộng theo nội dung, lưới hẹp lại. Chỉ kiểm 390, 768, 1280 px: bỏ sót lỗi chỉ lộ ở 1024 px hoặc 320 px.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S12_B05` (ví dụ `CNTT1_IT104_S12_B05`). Ở gốc kho có thư mục `starter` gồm `index.html`, `css/style.css`, `images/`, `ket_qua_kiem.md`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
