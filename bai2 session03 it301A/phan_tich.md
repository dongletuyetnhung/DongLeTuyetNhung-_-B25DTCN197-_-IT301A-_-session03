

### 1. Input / Output của từng chức năng (Trường hợp thường & Edge Cases)

- **Chức năng 1 — Xem kho sách (`summarize_stock` / `format_book_line` / `format_vnd`)**
  - **Đầu vào:** Danh sách `books` (mỗi phần tử là `[code, title, qty, price]`).
  - **Trường hợp thường:** In từng đầu sách từ số thứ tự `1`, kèm dòng tổng `Tổng: <a> đầu sách, <b> cuốn, trị giá <c>.` (trong đó trị giá từng đầu sách là `qty * price`, định dạng tiền `86.000đ`).
  - **Edge cases:** Kho rỗng in dòng tổng `Tổng: 0 đầu sách, 0 cuốn, trị giá 0đ.`; đầu sách tồn `0` vẫn hiển thị bình thường.

- **Chức năng 2 — Nhập sách (`find_book`, `add_stock`, `add_book`)**
  - **Đầu vào:** Mã sách (`str`), nếu mã đã có thì nhập thêm số lượng (`int > 0`); nếu mã mới thì nhập tên sách (`str`), giá bán (`int > 0`), số lượng (`int > 0`).
  - **Trường hợp thường:**
    - Mã đã có (không phân biệt hoa/thường, bỏ khoảng trắng hai đầu): cộng dồn số tồn và in `Đã cộng thêm sách. Tồn mới: <tồn mới>.`.
    - Mã mới: chuẩn hóa mã in hoa, tên/mã bỏ khoảng trắng hai đầu, thêm vào cuối danh sách kho và in `Đã thêm sách mới <MÃ>. Kho có <n> đầu sách.`.
  - **Bẫy 1 & Bẫy 3:**
    - Số lượng hoặc giá bán sai (`0`, `-2`, `2.5`, `abc`, bỏ trống): `main.py` in `Lỗi: Số lượng phải là số nguyên dương.` hoặc `Lỗi: Giá bán phải là số nguyên dương.`, kho giữ nguyên.
    - Thêm sách mới thiếu thông tin hoặc trùng mã: `add_book` báo `ValueError` với đúng thông báo trong docstring; `main.py` in `Lỗi: <thông báo>`, kho giữ nguyên.

- **Chức năng 3 — Bán sách (`sell_book`)**
  - **Đầu vào:** `books` (`list`), `code` (`str`), `qty` (`int`).
  - **Trường hợp thường:** Trừ `qty` khỏi số tồn của đầu sách khớp mã và in số cuốn còn lại (ví dụ `Đã bán <qty> cuốn. Còn lại: <còn> cuốn.`). Bán đúng bằng số tồn thì còn `0` cuốn.
  - **Bẫy 1 & Bẫy 2:**
    - Số lượng bán sai: `Lỗi: Số lượng phải là số nguyên dương.`.
    - Mã không có trong kho: `Lỗi: Mã sách <MÃ> không có trong kho.`.
    - Bán quá tồn: `Lỗi: Không đủ sách: còn <n> cuốn`, tồn giữ nguyên.

- **Chức năng 4 — Top 3 sách tồn nhiều nhất (`top_stock_books`)**
  - **Đầu vào:** `books` (`list`), `limit=3` (`int`).
  - **Trường hợp thường:** Trả về tối đa 3 đầu sách có số tồn giảm dần; nếu số tồn bằng nhau thì giữ nguyên thứ tự xuất hiện ban đầu trong kho (nhờ tính ổn định của Python `sort` với key `(-item[2], idx)`). Kho gốc không bị đổi thứ tự.

- **Chức năng 5 — Thoát**
  - Chọn `5` tại menu chính: in `Đã đóng sổ kho. Hẹn gặp lại!` và kết thúc chương trình.

- **Bẫy 4 — Lựa chọn menu không hợp lệ**
  - Nhập sai (`abc`, `7`, `2.5`, rỗng): in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại menu.

---

### 2. Luồng chương trình (Mã giả)

```text
Khởi tạo books = make_books()
Lặp vô hạn:
    In menu 5 chức năng
    Đọc choice = input("Chọn chức năng (1-5): ").strip()
    Nếu choice không thuộc {"1", "2", "3", "4", "5"}:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        Tiếp tục vòng lặp

    Nếu choice == "1":
        Với từng (idx, book) từ 1 trong books:
            In "<idx>. <code> | <title> | tồn <qty> | <format_vnd(price)>"
        Tính total_books, total_qty, total_value = summarize_stock(books)
        In "Tổng: <total_books> đầu sách, <total_qty> cuốn, trị giá <format_vnd(total_value)>."

    Nếu choice == "2":
        Đọc raw_code = input("Mã sách: ")
        Tìm sách theo raw_code trong books
        Nếu tìm thấy:
            In "Mã đã có: <title> (tồn <qty>)."
            Đọc raw_add_qty = input("Số lượng nhập thêm: ")
            Kiểm tra số nguyên dương; nếu sai in lỗi và quay lại menu
            Cộng dồn tồn và in "Đã cộng thêm sách. Tồn mới: <new_qty>."
        Ngược lại:
            Đọc title = input("Tên sách: ")
            Đọc raw_price = input("Giá bán (đồng): ")
            Đọc raw_qty = input("Số lượng nhập: ")
            Kiểm tra giá bán và số lượng nguyên dương; gọi add_book(...)
            Bắt ValueError nếu có để in "Lỗi: <message>"
            Nếu thành công, in "Đã thêm sách mới <CODE>. Kho có <len(books)> đầu sách."

    Nếu choice == "3":
        Đọc raw_code = input("Mã sách: ")
        Đọc raw_qty = input("Số lượng bán: ")
        Kiểm tra số nguyên dương; gọi sell_book(...)
        Bắt ValueError nếu có để in "Lỗi: <message>"
        Nếu thành công, in thông báo còn lại

    Nếu choice == "4":
        Lấy danh sách top_books = top_stock_books(books, 3)
        In "Top 3 sách tồn nhiều nhất:"
        Với từng (idx, book) từ 1 trong top_books:
            In "<idx>. <code> | <title> | tồn <qty> | <format_vnd(price)>"

    Nếu choice == "5":
        In "Đã đóng sổ kho. Hẹn gặp lại!"
        Thoát vòng lặp