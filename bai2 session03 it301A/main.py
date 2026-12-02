from kho_sach import (
    add_book,
    add_stock,
    find_book_index,
    format_vnd,
    make_books,
    sell_book,
    summarize_stock,
    top_stock_books,
    validate_positive_int,
)


def _print_menu():
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def _parse_positive_int_input(raw_text, label):
    """Chuyển chuỗi nhập thành số nguyên dương; nếu sai raise ValueError."""
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError(f"{label} phải là số nguyên dương.")
    if cleaned.startswith("+"):
        cleaned = cleaned[1:]
    if not cleaned.isdigit():
        raise ValueError(f"{label} phải là số nguyên dương.")
    return validate_positive_int(int(cleaned), label)


def _handle_view_books(books):
    for index, book in enumerate(books, start=1):
        code, title, qty, price = book
        print(f"{index}. {code} | {title} | tồn {qty} | {format_vnd(price)}")
    total_books, total_qty, total_value = summarize_stock(books)
    print(
        f"Tổng: {total_books} đầu sách, {total_qty} cuốn, "
        f"trị giá {format_vnd(total_value)}."
    )


def _handle_import_book(books):
    raw_code = input("Mã sách: ")
    idx = find_book_index(books, raw_code)

    if idx != -1:
        book = books[idx]
        print(f"Mã đã có: {book[1]} (tồn {book[2]}).")
        raw_add_qty = input("Số lượng nhập thêm: ")
        try:
            add_qty = _parse_positive_int_input(raw_add_qty, "Số lượng")
            updated = add_stock(books, raw_code, add_qty)
            print(f"Đã cộng thêm sách. Tồn mới: {updated[2]}.")
        except ValueError as err:
            print(f"Lỗi: {err}")
        return

    title = input("Tên sách: ")
    raw_price = input("Giá bán (đồng): ")
    raw_qty = input("Số lượng nhập: ")

    try:
        price = _parse_positive_int_input(raw_price, "Giá bán")
        qty = _parse_positive_int_input(raw_qty, "Số lượng")
        added = add_book(books, raw_code, title, price, qty)
        print(f"Đã thêm sách mới {added[0]}. Kho có {len(books)} đầu sách.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def _handle_sell_book(books):
    raw_code = input("Mã sách: ")
    raw_qty = input("Số lượng bán: ")
    try:
        qty = _parse_positive_int_input(raw_qty, "Số lượng")
        updated = sell_book(books, raw_code, qty)
        print(f"Đã bán {qty} cuốn. Còn lại: {updated[2]} cuốn.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def _handle_top_books(books):
    top_books = top_stock_books(books, 3)
    print("Top 3 sách tồn nhiều nhất:")
    for index, book in enumerate(top_books, start=1):
        code, title, qty, price = book
        print(f"{index}. {code} | {title} | tồn {qty} | {format_vnd(price)}")


def run():
    books = make_books()
    while True:
        _print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice not in {"1", "2", "3", "4", "5"}:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == "1":
            _handle_view_books(books)
        elif choice == "2":
            _handle_import_book(books)
        elif choice == "3":
            _handle_sell_book(books)
        elif choice == "4":
            _handle_top_books(books)
        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break


if __name__ == "__main__":
    run()