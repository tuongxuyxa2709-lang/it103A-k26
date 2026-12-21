# Nhật ký giữ - sửa - loại bỏ: trang Chuyển Trọ Nhẹ

Họ tên: Ha Manh Tuong
Lớp: CNTT4

Mỗi dòng là một đoạn mã bạn đã soát (ghi tệp và dòng). Ít nhất 6 dòng, trong đó ít nhất 2 dòng "Giữ".
Cột bằng chứng ghi điều công cụ báo hoặc điều bạn đo được: tên mục của script, thông báo của trình kiểm W3C, quy tắc bị gạch ngang trong ngăn Styles, giá trị trong ngăn Computed, tỷ lệ tương phản DevTools ghi, phông trong mục Rendered Fonts.

| Đoạn mã (tệp, dòng) | Quyết định | Lý do | Bằng chứng |
|---|---|---|---|
| `class="btn btn-primary"` (`index.html`, dòng 28) | Giữ | Phần chung của nút nằm ở `.btn`, phần riêng ở `.btn-primary`: một phần tử mang hai lớp là cách dùng lại thành phần | Ngăn Styles của nút: cả `.btn` và `.btn-primary` cùng áp, không khai báo nào bị gạch ngang giữa hai quy tắc này |
| `<link>` Google Fonts `Barlow` 400;700 (`index.html`, dòng 7–9) | Giữ | Đã có `preconnect`, tải đúng độ đậm 400 và 700 và đặt trước `css/style.css` | DevTools mục Rendered Fonts hiển thị `Barlow`; `kiem_tra.py` qua mục `phong_dung_ma_nhung` |
| `font-family: 'Barlow', Arial, sans-serif;` (`css/style.css`, dòng 4) | giữ | Đặt đúng phông ưu tiên kèm phông dự phòng an toàn và họ phông chung | `kiem_tra.py` qua mục `phong_co_du_phong`; ngăn Computed của `body` hiện đúng danh sách phông|
| `color: #ffffff;` trong `.btn-primary` (`css/style.css`, dòng 56) | sửa| Sai màu chữ trên nền cam `#f2a541` so với bản thiết kế, tương phản thấp dưới ngưỡng 4,5:1. Đổi thành `color: #2b1a0b;` | Bộ chọn màu trên DevTools báo tỷ lệ tương phản không đạt; đối chiếu bảng màu `yeu_cau_gui_ai.md`  |
| `#lien-he { font-weight: 400; text-decoration: underline; color: #0b63c5; }` (`css/style.css`, dòng 82–86) | Sửa | Bộ chọn ID nhắm vào cả `<section id="lien-he">` làm mọi chữ bên trong (kể cả tiêu đề và đoạn văn) bị gạch chân xanh dương. Đổi thành `#lien-he p a:not(.btn)` để chỉ định dạng liên kết trong câu mà không làm hỏng nút `.btn` | Kiểm tra ở 390 px và ngăn Styles thấy cả tiêu đề `h2` và `<p>` trong `#lien-he` bị kế thừa/áp màu `#0b63c5` và gạch chân |
| `class="btn btn-secondary"` (`index.html`, dòng 29 và 51) | Giữ | Dùng chung bộ lớp `.btn` và `.btn-secondary` cho hai nút phụ ở cả khối `.hero` và `#lien-he` để đảm bảo nhất quán | Ngăn Styles hiển thị đúng các thuộc tính từ `.btn` và `.btn-secondary`, không bị ghi đè sai |

## Công cụ nào thấy vấn đề nào

| Vấn đề (tệp, dòng) | Script | Trình kiểm W3C | DevTools (Styles, Computed, tương phản, Rendered Fonts) | So với bản thiết kế ở 390 px |
| Vấn đề (tệp, dòng) | Script | Trình kiểm W3C | DevTools (Styles, Computed, tương phản, Rendered Fonts) | So với bản thiết kế ở 390 px |
|---|---|---|---|---|
| `.btn-primary` sai màu chữ `#ffffff` (`css/style.css`, dòng 56) | không | không | thấy | thấy |
| `#lien-he` áp gạch chân và màu `#0b63c5` lên cả khối (`css/style.css`, dòng 82–86) | không | không | thấy | thấy |

## Việc dùng AI (bỏ trống nếu không dùng)

- Tôi đã hỏi: ...
- Đề xuất tôi giữ, và cách tôi kiểm chứng: ...
- Đề xuất tôi loại, và vì sao: ...
