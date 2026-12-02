from don_hang import (
    add_order,
    count_by_district,
    find_order,
    format_vnd,
    make_orders,
    summarize_orders,
)


def _print_menu():
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def _parse_cod_input(raw_cod):
    """Chuyển chuỗi nhập tiền thu hộ sang int không âm, hoặc trả về lỗi nếu sai."""
    cleaned = raw_cod.strip()
    if not cleaned:
        return None, "Tiền thu hộ phải là số nguyên không âm."
  
    if cleaned.startswith("+"):
        cleaned = cleaned[1:]
    if not cleaned.isdigit():
        return None, "Tiền thu hộ phải là số nguyên không âm."
    return int(cleaned), None


def _handle_view_orders(orders):
    for index, order in enumerate(orders, start=1):
        code, recipient, district, cod = order
        print(f"{index}. {code} | {recipient} | {district} | {format_vnd(cod)}")
    total_count, total_cod = summarize_orders(orders)
    print(f"Tổng: {total_count} đơn, thu hộ {format_vnd(total_cod)}")


def _handle_add_order(orders):
    code = input("Nhập mã đơn: ")
    recipient = input("Nhập người nhận: ")
    district = input("Nhập quận: ")
    raw_cod = input("Nhập tiền thu hộ: ")

    cod_value, parse_err = _parse_cod_input(raw_cod)
    if parse_err is not None:
        print(f"Lỗi: {parse_err}")
        return

    try:
        added = add_order(orders, code, recipient, district, cod_value)
        print(f"Đã thêm đơn {added[0]}. Hiện có {len(orders)} đơn.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def _handle_search_order(orders):
    query_code = input("Nhập mã đơn: ")
    normalized_code = query_code.strip().upper()
    found_order, comparisons = find_order(orders, query_code)

    if found_order is not None:
        code, recipient, district, cod = found_order
        print(
            f"Tìm thấy: {code} | {recipient} | {district} | {format_vnd(cod)} "
            f"(đã so sánh {comparisons} mã)."
        )
    else:
        print(f"Không tìm thấy đơn {normalized_code} (đã so sánh {comparisons} mã).")


def _handle_count_district(orders):
    raw_district = input("Nhập tên quận: ")
    cleaned_district = raw_district.strip()
    count = count_by_district(orders, cleaned_district)
    print(f"Quận {cleaned_district} có {count} đơn.")


def run():
    orders = make_orders()
    while True:
        _print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice not in {"1", "2", "3", "4", "5"}:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == "1":
            _handle_view_orders(orders)
        elif choice == "2":
            _handle_add_order(orders)
        elif choice == "3":
            _handle_search_order(orders)
        elif choice == "4":
            _handle_count_district(orders)
        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break


if __name__ == "__main__":
    run()