from check_in import (
    baggage_stats,
    check_in,
    make_passengers,
    normalize_and_validate_code,
    search_early_stop,
    search_sequential,
)


def _print_main_menu():
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def _parse_positive_int(raw_text, error_message):
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError(error_message)
    if cleaned.startswith("+"):
        cleaned = cleaned[1:]
    if not cleaned.isdigit():
        raise ValueError(error_message)
    value = int(cleaned)
    if value <= 0:
        raise ValueError(error_message)
    return value


def _parse_baggage_input(raw_text):
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError("Hành lý ký gửi phải là số nguyên từ 0 đến 40.")
    if cleaned.startswith("+"):
        cleaned = cleaned[1:]
    if not cleaned.isdigit():
        raise ValueError("Hành lý ký gửi phải là số nguyên từ 0 đến 40.")
    return int(cleaned)


def _print_passenger_list(items, start_index=1):
    for offset, passenger in enumerate(items):
        code, full_name, baggage_kg = passenger
        print(f"{start_index + offset}. {code} | {full_name} | {baggage_kg} kg")


def _handle_view_passengers(passengers):
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    sub_choice = input("Chọn cách xem: ").strip()

    if sub_choice not in {"1", "2", "3"}:
        print("Lựa chọn không hợp lệ.")
        return

    if sub_choice == "1":
        _print_passenger_list(passengers, start_index=1)
        print(f"Tổng: {len(passengers)} hành khách")
        return

    raw_k = input("Số hành khách: ")
    try:
        k = _parse_positive_int(raw_k, "Lỗi: Số hành khách phải là số nguyên dương.")
    except ValueError as err:
        print(str(err))
        return

    total = len(passengers)
    if sub_choice == "2":
        selected = passengers[:k]
        _print_passenger_list(selected, start_index=1)
    else:
        count_tail = min(k, total)
        start_idx = total - count_tail
        selected = passengers[start_idx:]
        _print_passenger_list(selected, start_index=start_idx + 1)


def _handle_check_in(passengers):
    raw_code = input("Mã đặt chỗ: ")
    full_name = input("Họ tên: ")
    raw_baggage = input("Hành lý ký gửi (kg): ")

    try:
        baggage_kg = _parse_baggage_input(raw_baggage)
        position, total = check_in(passengers, raw_code, full_name, baggage_kg)
        normalized_code = normalize_and_validate_code(raw_code)
        print(f"Đã check-in {normalized_code} ở vị trí {position}/{total}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def _handle_search(passengers):
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    mode = input("Chọn cách tìm: ").strip()

    if mode not in {"1", "2"}:
        print("Lựa chọn không hợp lệ.")
        return

    raw_code = input("Mã đặt chỗ: ")
    try:
        normalized_code = normalize_and_validate_code(raw_code)
        if mode == "1":
            found, comparisons = search_sequential(passengers, raw_code)
            label = "Tìm tuần tự"
        else:
            found, comparisons = search_early_stop(passengers, raw_code)
            label = "Tìm có dừng sớm"
    except ValueError as err:
        print(f"Lỗi: {err}")
        return

    if found is not None:
        code, full_name, baggage_kg = found
        print(
            f"{label}: {code} | {full_name} | {baggage_kg} kg "
            f"(so sánh {comparisons} mã)."
        )
    else:
        print(f"{label}: không có {normalized_code} (so sánh {comparisons} mã).")


def _handle_baggage_stats(passengers):
    total_kg, over_20_count = baggage_stats(passengers)
    print(f"Tổng hành lý: {total_kg} kg | Số hành khách vượt 20 kg: {over_20_count}")


def run():
    passengers = make_passengers()
    while True:
        _print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice not in {"1", "2", "3", "4", "5"}:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == "1":
            _handle_view_passengers(passengers)
        elif choice == "2":
            _handle_check_in(passengers)
        elif choice == "3":
            _handle_search(passengers)
        elif choice == "4":
            _handle_baggage_stats(passengers)
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!.")
            break


if __name__ == "__main__":
    run()