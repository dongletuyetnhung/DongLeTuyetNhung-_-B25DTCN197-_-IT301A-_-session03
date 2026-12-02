

### 1. Input / Output của từng chức năng (Trường hợp thường & Edge Cases)

- **Chức năng 1 — Xem danh sách đơn và tổng tiền thu hộ (`format_order_line` / duyệt danh sách & cộng `cod`)**
  - **Đầu vào:** Danh sách đơn `orders` (mỗi phần tử là `[code, recipient, district, cod]`).
  - **Trường hợp thường:** Trả về/in từng đơn theo số thứ tự từ `1` (định dạng tiền có dấu chấm phân tách nghìn + `đ`, ví dụ `350.000đ`), kèm dòng tổng `Tổng: <n> đơn, thu hộ <tong>đ`. Nếu danh sách rỗng: `Tổng: 0 đơn, thu hộ 0đ`.
  - **Edge cases:** Tiền thu hộ bằng `0` hiển thị `0đ`; danh sách rỗng không lỗi và tổng thu hộ bằng `0đ`.

- **Chức năng 2 — Thêm đơn mới (`add_order(orders, code, recipient, district, cod)`)**
  - **Đầu vào:** `orders` (`list`), `code` (`str`), `recipient` (`str`), `district` (`str`), `cod` (`int`).
  - **Trường hợp thường:** Chuẩn hóa `code` (`strip().upper()`), `recipient` (`strip()`), `district` (`strip()`); nối đơn mới vào cuối `orders` và in/báo thành công `Đã thêm đơn <mã>. Hiện có <n> đơn.`.
  - **Bẫy 1 (Dữ liệu thêm đơn sai):** Báo `ValueError` với đúng thông báo trong docstring khi:
    - Mã đơn trống sau khi `strip()`.
    - Mã đơn đã tồn tại (so sánh sau chuẩn hóa hoa/thường và khoảng trắng, ví dụ `gh1001` trùng `GH1001`).
    - Người nhận trống sau khi `strip()`.
    - Quận trống sau khi `strip()`.
    - Tiền thu hộ không phải số nguyên không âm (loại trừ `bool` trong Python, số âm như `-5000`, số thực `12.5`, chuỗi `"abc"`, v.v.).
    - Khi có lỗi, `orders` giữ nguyên không bị sửa đổi; `main.py` bắt `ValueError` và in `Lỗi: <thông báo>`.

- **Chức năng 3 — Tra cứu đơn theo mã (`find_order(orders, code)`)**
  - **Đầu vào:** `orders` (`list`), `code` (`str`).
  - **Trường hợp thường:** Chuẩn hóa `code` (`strip().upper()`), duyệt tuần tự từ đầu đến cuối `orders`, đếm mỗi lần so sánh mã; dừng ngay khi tìm thấy. Trả về thông tin đơn tìm thấy kèm số lần so sánh mã, hoặc `Không tìm thấy đơn <mã> (đã so sánh <k> mã)`.
  - **Bẫy 2 (Mã gõ không chuẩn hoặc không có):** `  gh1003 ` chuẩn hóa thành `GH1003` và tìm thấy; mã không có duyệt hết `len(orders)` phần tử nên số lần so sánh bằng số đơn `n`.

- **Chức năng 4 — Đếm đơn theo quận (`count_by_district(orders, district)`)**
  - **Đầu vào:** `orders` (`list`), `district` (`str`).
  - **Trường hợp thường:** Chuẩn hóa tên quận (`strip()`), so sánh không phân biệt hoa/thường (`casefold()` / `lower()`), đếm số đơn khớp và trả về/in `Quận <tên> có <k> đơn`.
  - **Edge cases:** Quận có nhiều khoảng trắng thừa hoặc viết thường/hoa lẫn lộn vẫn đếm đúng; quận không có đơn nào trả về `0` đơn.

- **Chức năng 5 — Thoát**
  - **Đầu vào:** Chọn `5` ở menu chính.
  - **Đầu ra:** In `Đã lưu ca làm việc. Tạm biệt!` và kết thúc vòng lặp chương trình.

- **Bẫy 3 — Lựa chọn menu không hợp lệ (`abc`, `7`, `2.5`, chuỗi rỗng / Enter)**
  - `main.py` kiểm tra chuỗi nhập sau `strip()` phải là một trong các ký tự `"1"`, `"2"`, `"3"`, `"4"`, `"5"`. Nếu sai, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại menu mà không dừng chương trình.

---

### 2. Luồng chương trình (Mã giả)

```text
Khởi tạo orders = make_orders()
Lặp vô hạn:
    In menu 5 chức năng
    Đọc choice = input("Chọn chức năng (1-5): ").strip()
    Nếu choice không thuộc {"1", "2", "3", "4", "5"}:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        Tiếp tục vòng lặp

    Nếu choice == "1":
        Duyệt từng đơn (idx, order) trong orders (idx từ 1):
            In dòng "<idx>. <code_str> | <recipient> | <district> | <format_vnd(cod)>"
        Tính total_cod = tổng cod các đơn trong orders
        In "Tổng: <len(orders)> đơn, thu hộ <format_vnd(total_cod)>"

    Nếu choice == "2":
        Đọc code_in, recipient_in, district_in, cod_raw từ input()
        Chuyển cod_raw thành int nếu chuỗi hợp lệ (số nguyên không âm, không dấu thập phân)
        Gọi add_order(orders, code_in, recipient_in, district_in, cod_val)
        Nếu bắt được ValueError as err:
            In "Lỗi: " + str(err)
        Ngược lại:
            In "Đã thêm đơn <normalized_code>. Hiện có <len(orders)> đơn."

    Nếu choice == "3":
        Đọc query_code từ input()
        Gọi find_order(orders, query_code)
        Nếu tìm thấy:
            In "Tìm thấy: <code_str> | <recipient> | <district> | <format_vnd(cod)> (đã so sánh <compares> mã)."
        Ngược lại:
            In "Không tìm thấy đơn <normalized_code> (đã so sánh <compares> mã)."

    Nếu choice == "4":
        Đọc district_in từ input()
        Gọi count_by_district(orders, district_in)
        In "Quận <cleaned_district> có <count> đơn."

    Nếu choice == "5":
        In "Đã lưu ca làm việc. Tạm biệt!"
        Thoát vòng lặp