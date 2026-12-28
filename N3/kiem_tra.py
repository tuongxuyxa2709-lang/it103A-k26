"""Bài N3 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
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

k = BaiKiemCss(__file__, "N3")
k.bo_khung(tieu_de="Vườn ươm Mầm Xanh")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.lien_ket_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s11()
k.nhom("Viết lại ưu tiên điện thoại trước")
k.uu_tien_dien_thoai_s11(it_nhat=2)
k.co_khoi_s11("Hai khối @media: (min-width: 768px) và (min-width: 1024px)", (768, 1024))
k.thu_tu_truy_van_s11()
k.khoi_sau_goc_s11()
k.nhom("Thẻ cây ở bốn bề rộng")
for w, co_so in ((390, "100%"), (768, "48%"), (1024, "23%"), (1280, "23%")):
    with k.be_rong(w):
        k.co_so_s11(".plant-card", f"Ở {w} px kích thước cơ sở của thẻ cây là {co_so}", co_so, so=4)
k.nhom("Phần đầu trang")
with k.be_rong(390):
    k.hop_huong_dong(".site-header", "Ở 390 px phần đầu trang xếp dọc", huong="column")
    k.kieu_thang_s10(".site-nav ul", {"justify-content": "space-between"}, "Ở 390 px ba liên kết dàn đều hai đầu")
    k.kiem_gap_s09(".site-nav ul", "Ở 390 px các liên kết cách nhau 0.5rem", cot="0.5rem")
for w in (768, 1280):
    with k.be_rong(w):
        k.hop_linh_hoat(".site-header", f"Ở {w} px tên vườn và điều hướng ra hai mép, cùng tâm dọc",
                        mong={"justify-content": "space-between", "align-items": "center"}, con=(".site-name", ".site-nav"), so_con=2)
        k.hop_huong_dong(".site-header", f"Ở {w} px phần đầu trang xếp theo hàng, hết chỗ thì xuống dòng", huong="row", dong="wrap")
        k.kiem_gap_s09(".site-nav ul", f"Ở {w} px các liên kết cách nhau 1.5rem", cot="1.5rem")
k.ket_luan()
