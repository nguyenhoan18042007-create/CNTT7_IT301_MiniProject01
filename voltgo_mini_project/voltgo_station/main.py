"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
            if chon == "0":
                print("Tạm biệt!")
                break
            if chon == "1":
                hang, bien_so = tram.xe_den(input("Biển số: "), input("Phần trăm pin: "))
                ten_hang = "ưu tiên" if hang == "uu_tien" else "thường"
                print(f"Đã xếp {bien_so} vào hàng {ten_hang}.")
            elif chon == "2":
                bien_so = tram.goi_xe()
                print(f"Mời xe {bien_so} vào trụ sạc." if bien_so else "Không có xe đang chờ.")
            elif chon == "3":
                bien_so = chuan_hoa_bien_so(input("Biển số: "))
                if not tram.roi_hang(bien_so):
                    raise ValueError("Không tìm thấy xe trong hàng chờ")
                print(f"Xe {bien_so} đã rời hàng chờ.")
            elif chon == "4":
                uu_tien, thuong = tram.so_xe_cho()
                print(f"Ưu tiên ({uu_tien}): {noi(tram.hang_uu_tien.to_list())}")
                print(f"Thường ({thuong}): {noi(tram.hang_thuong.to_list())}")
                print(f"Vừa gọi: {noi(tram.gan_day)}")
            elif chon in ("5", "6", "7", "8"):
                if chon in ("5", "6"):
                    bien_so = chuan_hoa_bien_so(input("Biển số: "))
                    if chon == "5":
                        lich.dat_lich(bien_so)
                        print(f"Đã đặt lịch cho {bien_so}.")
                    elif lich.huy_lich(bien_so):
                        print(f"Đã huỷ lịch của {bien_so}.")
                    else:
                        print("Lỗi: Không có lịch của xe này")
                else:
                    hoan_tac = chon == "7"
                    bien_so = lich.hoan_tac() if hoan_tac else lich.lam_lai()
                    thao_tac = "hoàn tác" if hoan_tac else "làm lại"
                    print(f"Đã {thao_tac} thao tác của {bien_so}." if bien_so
                          else f"Không có thao tác để {thao_tac}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "9":
                try:
                    kwh = int(input("Số kWh: "))
                except ValueError:
                    kwh = 0
                if not 1 <= kwh <= 200:
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
            elif chon == "10":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, ms_list, ms_linked, ms_deque in do_goi_het((20000, 40000, 80000)):
                    print(f"{n} | {ms_list:.1f} | {ms_linked:.1f} | {ms_deque:.1f}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break
        print()


if __name__ == "__main__":
    main()
