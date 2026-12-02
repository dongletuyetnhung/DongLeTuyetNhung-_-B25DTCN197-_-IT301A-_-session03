from doanh_so import (
    add_sales,
    average_sales_text,
    best_and_worst,
    count_kpi,
    make_staff,
    ranked_staff,
    remove_staff,
    validate_positive_int,
)


def _print_main_menu():
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def _parse_positive_int_input(raw_text, label):
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError(f"{label} phải là số nguyên dương.")
    if cleaned.startswith("+"):
        cleaned = cleaned[1:]
    if not cleaned.isdigit():
        raise ValueError(f"{label} phải là số nguyên dương.")
    return validate_positive_int(int(cleaned), label)


def _print_staff_rows(rows):
    for index, person in enumerate(rows, start=1):
        code, full_name, sales = person
        print(f"{index}. {code} | {full_name} | {sales} triệu")


def _handle_view_board(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    sub_choice = input("Chọn cách xem: ").strip()

    if sub_choice == "1":
        _print_staff_rows(staff)
    elif sub_choice == "2":
        _print_staff_rows(ranked_staff(staff))
    else:
        print("Lựa chọn không hợp lệ.")


def _handle_update_staff(staff):
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    sub_choice = input("Chọn thao tác: ").strip()

    if sub_choice == "1":
        code = input("Mã nhân viên: ")
        raw_amount = input("Doanh số cộng thêm (triệu): ")
        try:
            amount = _parse_positive_int_input(raw_amount, "Doanh số")
            updated = add_sales(staff, code, amount)
            print(f"Đã cộng thêm doanh số cho {updated[0]}. Doanh số mới: {updated[2]} triệu.")
        except ValueError as err:
            print(f"Lỗi: {err}")
    elif sub_choice == "2":
        code = input("Mã nhân viên: ")
        try:
            removed = remove_staff(staff, code)
            print(f"Đã xóa nhân viên {removed[0]} - {removed[1]}.")
        except ValueError as err:
            print(f"Lỗi: {err}")
    else:
        print("Lựa chọn không hợp lệ.")


def _handle_best_and_worst(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    best, worst = best_and_worst(staff)
    print(f"Cao nhất: {best[0]} | {best[1]} | {best[2]} triệu")
    print(f"Thấp nhất: {worst[0]} | {worst[1]} | {worst[2]} triệu")


def _handle_statistics(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    sub_choice = input("Chọn thống kê: ").strip()

    if sub_choice == "1":
        raw_kpi = input("Ngưỡng KPI (triệu): ")
        try:
            kpi = _parse_positive_int_input(raw_kpi, "Ngưỡng KPI")
            reached, total = count_kpi(staff, kpi)
            print(f"Đạt KPI {kpi} triệu: {reached}/{total} nhân viên.")
        except ValueError as err:
            print(f"Lỗi: {err}")
    elif sub_choice == "2":
        avg_text = average_sales_text(staff)
        print(f"Doanh số trung bình: {avg_text} triệu.")
    else:
        print("Lựa chọn không hợp lệ.")


def run():
    staff = make_staff()
    while True:
        _print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice not in {"1", "2", "3", "4", "5"}:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == "1":
            _handle_view_board(staff)
        elif choice == "2":
            _handle_update_staff(staff)
        elif choice == "3":
            _handle_best_and_worst(staff)
        elif choice == "4":
            _handle_statistics(staff)
        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!.")
            break


if __name__ == "__main__":
    run()