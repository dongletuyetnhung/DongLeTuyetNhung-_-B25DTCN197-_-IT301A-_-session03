

### 1. Input / Output của từng chức năng (Trường hợp thường & Edge Cases)

- **Chức năng 1 — Xem danh sách hành khách (menu phụ 1, 2, 3):**
  - Đầu vào: `passengers` (`list` các phần tử `[code, full_name, baggage_kg]`), chế độ xem `1` (toàn bộ), `2` (`k` người đầu), hoặc `3` (`k` người cuối), kèm số nguyên dương `k` khi chọn `2` hoặc `3`.
  - Trường hợp thường:
    - Chế độ `1`: in tất cả hành khách kèm chỉ số từ `1` và dòng `Tổng: <n> hành khách`.
    - Chế độ `2`: in tối đa `k` hành khách đầu tiên (nếu `k > n` thì in tất cả).
    - Chế độ `3`: in tối đa `k` hành khách cuối cùng theo đúng thứ tự từ trên xuống dưới (nếu `k > n` thì in tất cả).
  - Bẫy 4: `k` không phải số nguyên dương (`0`, `-1`, `2.5`, `abc`, rỗng) -> `Lỗi: Số hành khách phải là số nguyên dương.`; menu phụ sai -> `Lựa chọn không hợp lệ.`.

- **Chức năng 2 — Check-in hành khách (`check_in`):**
  - Đầu vào: `passengers` (`list`), `code` (`str`), `full_name` (`str`), `baggage_kg` (`int`).
  - Trường hợp thường: chuẩn hóa mã đặt chỗ (`strip().upper()`, gồm đúng 2 chữ cái ASCII rồi 3 chữ số), chuẩn hóa họ tên (`strip()`), chèn vào đúng vị trí để danh sách vẫn tăng dần theo mã đặt chỗ và trả về vị trí `1..n` cùng tổng số hành khách `n`; `main.py` in `Đã check-in <MÃ> ở vị trí <i>/<n>.`.
  - Bẫy 1: mã sai định dạng (ví dụ `A1234`, `AB12`, rỗng) -> báo `ValueError` với thông báo `Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số.`.
  - Bẫy 2: mã đã tồn tại trong danh sách -> `Mã đặt chỗ đã tồn tại.`; họ tên trống -> `Họ tên không được để trống.`; hành lý không phải số nguyên từ `0` đến `40` (kể cả `bool`, số âm, `41`, `12.5`, chuỗi) -> `Hành lý ký gửi phải là số nguyên từ 0 đến 40.`. Khi có lỗi, danh sách giữ nguyên.
  - Bẫy 3: mã nhỏ hơn mọi mã hiện có chèn vào vị trí `1`; mã lớn hơn mọi mã hiện có chèn vào cuối danh sách (vị trí `n`).

- **Chức năng 3 — Tra cứu mã đặt chỗ (`search_sequential`, `search_early_stop`):**
  - Đầu vào: `passengers` (`list`), `code` (`str`), chế độ tìm `1` (tuần tự) hoặc `2` (dừng sớm).
  - Trường hợp thường: chuẩn hóa mã `strip().upper()`; nếu tìm thấy trả về bản ghi và số lần so sánh mã; nếu không thấy trả về `None` và số lần so sánh mã.
  - Bẫy 1: mã tra cứu sai định dạng -> `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số.`.
  - Bẫy 4: menu phụ sai -> `Lựa chọn không hợp lệ.`.

- **Chức năng 4 — Thống kê hành lý (`baggage_stats`):**
  - Đầu vào: `passengers` (`list`).
  - Trường hợp thường: duyệt một lượt để tính tổng số kg hành lý và đếm số hành khách có `baggage_kg > 20`, không tạo list phụ.

- **Chức năng 5 — Thoát & Bẫy menu chính:**
  - Chọn `5`: in `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!.` và dừng.
  - Menu chính sai (`abc`, `7`, `2.5`, rỗng): in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại.

---

### 2. Luồng chương trình (Mã giả)

```text
Khởi tạo passengers = make_passengers()
Lặp vô hạn:
    In menu chính (1..5)
    Đọc choice = input("Chọn chức năng (1-5): ").strip()
    Nếu choice không thuộc {"1", "2", "3", "4", "5"}:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        Tiếp tục vòng lặp

    Nếu choice == "1":
        In menu phụ xem danh sách (1, 2, 3)
        Đọc sub = input("Chọn cách xem: ").strip()
        Nếu sub không thuộc {"1", "2", "3"}:
            In "Lựa chọn không hợp lệ."
        Ngược lại nếu sub == "1":
            In toàn bộ hành khách và "Tổng: <len(passengers)> hành khách"
        Ngược lại nếu sub == "2" hoặc "3":
            Đọc raw_k = input("Số hành khách: ")
            Kiểm tra số nguyên dương; nếu sai in "Lỗi: Số hành khách phải là số nguyên dương."
            Lấy slices tương ứng (đầu hoặc cuối, tối đa len(passengers)) và in từng dòng

    Nếu choice == "2":
        Đọc code, full_name, raw_baggage từ input()
        Kiểm tra raw_baggage là số nguyên 0..40; gọi check_in(passengers, code, full_name, baggage)
        Bắt ValueError nếu có -> in "Lỗi: <message>"
        Nếu thành công -> in "Đã check-in <CODE> ở vị trí <pos>/<total>."

    Nếu choice == "3":
        In menu phụ tìm kiếm (1, 2)
        Đọc mode = input("Chọn cách tìm: ").strip()
        Nếu mode không thuộc {"1", "2"}:
            In "Lựa chọn không hợp lệ."
        Ngược lại:
            Đọc raw_code = input("Mã đặt chỗ: ")
            Kiểm tra định dạng mã; gọi search_sequential hoặc search_early_stop
            In kết quả tìm thấy hoặc không có <CODE>, kèm số lần so sánh mã

    Nếu choice == "4":
        Tính total_kg, over_20_count = baggage_stats(passengers)
        In tổng kg và số hành khách vượt 20 kg

    Nếu choice == "5":
        In "Đóng quầy check-in. Chúc chuyến bay tốt đẹp!."
        Thoát vòng lặp