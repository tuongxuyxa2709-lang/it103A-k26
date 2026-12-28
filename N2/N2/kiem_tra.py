"""Bài N2 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
Script đọc mã như đã viết. Bố cục thật (số phần tử mỗi dòng, bề rộng, cuộn ngang) xem bằng chế độ thiết bị của trình duyệt.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "N2")
k.bo_khung(tieu_de="Nhà thi đấu cầu lông Lông Vũ")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.lien_ket_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s11()
k.nhom("Hai khối truy vấn phương tiện")
k.co_khoi_s11("Hai khối @media: (min-width: 768px) và (min-width: 1024px)", (768, 1024))
k.uu_tien_dien_thoai_s11(it_nhat=2)
k.thu_tu_truy_van_s11()
k.khoi_sau_goc_s11()
k.nhom("Bản điện thoại (390 px) giữ nguyên")
with k.be_rong(390):
    k.hop_huong_dong(".site-header", "Ở 390 px phần đầu trang xếp dọc", huong="column")
    k.kieu_thang_s10(".site-nav ul", {"justify-content": "space-between"}, "Ở 390 px bốn liên kết dàn đều hai đầu")
    k.kiem_gap_s09(".site-nav ul", "Ở 390 px khoảng cách liên kết 0.5rem", cot="0.5rem")
    k.phan_tu_co_gian(".search-form input", "Ở 390 px ô nhập nhận chỗ thừa của dòng", gian_toi_thieu=1)
k.nhom("Từ 768 px")
with k.be_rong(768):
    k.hop_linh_hoat(".site-header", "Ở 768 px phần đầu trang: hai khối đầu và cuối ra hai mép, cùng tâm dọc",
                    mong={"justify-content": "space-between", "align-items": "center"}, con=(".site-name", ".search-form", ".site-nav"), so_con=3)
    k.hop_huong_dong(".site-header", "Ở 768 px phần đầu trang xếp theo hàng, hết chỗ thì xuống dòng", huong="row", dong="wrap")
    k.kieu_thang_s10(".site-nav ul", {"justify-content": ("flex-start", "start", "normal")}, "Ở 768 px liên kết dồn về đầu dòng")
    k.kiem_gap_s09(".site-nav ul", "Ở 768 px các liên kết cách nhau 1rem", cot="1rem")
    k.kieu_thang_s10("h1", {"font-size": "1.75rem"}, "Ở 768 px tiêu đề trang giữ cỡ 1.75rem")
k.nhom("Từ 1024 px")
for w in (1024, 1280):
    with k.be_rong(w):
        k.kiem_gap_s09(".site-nav ul", f"Ở {w} px các liên kết cách nhau 2rem", cot="2rem")
        k.kieu_thang_s10("h1", {"font-size": "2.25rem"}, f"Ở {w} px tiêu đề trang cỡ 2.25rem")
k.ket_luan()
