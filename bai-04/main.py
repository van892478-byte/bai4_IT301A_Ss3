"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    for stt, nhan_vien in enumerate(rows, start=1):
        print(f"{stt}. {format_staff(nhan_vien)}")


def view_menu(staff):
    """Chức năng 1, menu phụ: 1 theo thứ tự trong bảng, 2 xếp hạng doanh số giảm dần."""
    if not staff:
        print(EMPTY)
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    lua_chon = input("Chọn cách xem: ").strip()

    if lua_chon == "1":
        print_rows(staff)
    elif lua_chon == "2":
        print_rows(ranking(staff))
    else:
        print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    """Chức năng 2, menu phụ: 1 cộng doanh số đơn mới, 2 xóa nhân viên nghỉ việc."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    lua_chon = input("Chọn thao tác: ").strip()

    if lua_chon == "1":
        ma_nhap = input("Mã nhân viên: ")
        tien_nhap = input("Doanh số đơn mới (triệu): ")
        try:
            nhan_vien = add_sales(staff, ma_nhap, tien_nhap)
            print(f"Đã cập nhật: {format_staff(nhan_vien)}")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
    elif lua_chon == "2":
        ma_nhap = input("Mã nhân viên cần xóa: ")
        try:
            nhan_vien = remove_staff(staff, ma_nhap)
            print(f"Đã xóa {nhan_vien[0]} - {nhan_vien[1]}. Còn {len(staff)} nhân viên.")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
    else:
        print("Lựa chọn không hợp lệ.")


def stats_menu(staff):
    """Chức năng 4, menu phụ: 1 đếm nhân viên đạt KPI (hỏi ngưỡng), 2 doanh số trung bình."""
    if not staff:
        print(EMPTY)
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    lua_chon = input("Chọn thống kê: ").strip()

    if lua_chon == "1":
        nguong_nhap = input("Ngưỡng KPI (triệu): ")
        try:
            so_dat = count_kpi(staff, nguong_nhap)
            nguong = int(nguong_nhap.strip())
            print(f"Đạt KPI {nguong} triệu: {so_dat}/{len(staff)} nhân viên.")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
    elif lua_chon == "2":
        trung_binh = average_sales(staff)
        chuoi_tb = f"{trung_binh:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {chuoi_tb} triệu.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    staff = make_staff()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()
        if lua_chon == "1":
            view_menu(staff)
        elif lua_chon == "2":
            update_menu(staff)
        elif lua_chon == "3":
            cao_nhat, thap_nhat = best_and_worst(staff)
            if cao_nhat is None:
                print(EMPTY)
            else:
                print(f"Cao nhất: {format_staff(cao_nhat)}")
                print(f"Thấp nhất: {format_staff(thap_nhat)}")
        elif lua_chon == "4":
            stats_menu(staff)
        elif lua_chon == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
