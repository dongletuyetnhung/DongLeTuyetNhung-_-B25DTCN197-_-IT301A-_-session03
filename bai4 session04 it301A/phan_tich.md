

### 1. Input / Output của từng chức năng (Trường hợp thường & Edge Cases)

- **Chức năng 1 — Xem bảng doanh số (menu phụ `1` hoặc `2`):**
  - Đầu vào: `staff` (`list` các phần tử `[code, full_name, sales]`), cách xem `1` (theo thứ tự trong bảng) hoặc `2` (xếp hạng doanh số giảm dần, bằng nhau giữ thứ tự trong bảng).
  - Trường hợp thường: liệt kê từng nhân viên từ `1` theo định dạng `<stt>. <mã> | <họ tên> | <doanh số> triệu`.
  - Bẫy 1 (Doanh số bằng nhau): khi xếp hạng giảm dần, các nhân viên có cùng doanh số giữ nguyên thứ tự xuất hiện ban đầu trong bảng (nhờ tính ổn định của thuật toán sắp xếp Python và `key=lambda item: -item[2]`). Bảng gốc không thay đổi.
  - Bẫy 3 (Bảng rỗng): nếu `staff` rỗng, in `Chưa có nhân viên nào.`.
  - Bẫy 4 (Menu phụ sai): nhập khác `1`, `2` -> in `Lựa chọn không hợp lệ.`.

- **Chức năng 2 — Cập nhật nhân viên (menu phụ `1` hoặc `2`):**
  - Chế độ `1` (Cộng doanh số đơn mới): nhận mã nhân viên (`str`) và doanh số cộng thêm (`int > 0`). Nếu hợp lệ, cộng dồn vào doanh số của nhân viên và thông báo cập nhật.
  - Chế độ `2` (Xóa nhân viên nghỉ việc): nhận mã nhân viên (`str`), xóa nhân viên khỏi `staff` và thông báo đã xóa.
  - Bẫy 2: mã không có -> báo `Lỗi: Không có nhân viên <MÃ>.`; doanh số cộng thêm không phải số nguyên dương (`0`, số âm, số thực, chữ, rỗng) -> báo lỗi theo docstring, bảng giữ nguyên.
  - Bẫy 4 (Menu phụ sai): nhập khác `1`, `2` -> in `Lựa chọn không hợp lệ.`.

- **Chức năng 3 — Cao nhất và thấp nhất (`best_and_worst`):**
  - Đầu vào: `staff` (`list`).
  - Trường hợp thường: trả về `(best_staff, worst_staff)`; `main.py` in hai dòng `Cao nhất: <mã> | <họ tên> | <doanh số> triệu` và `Thấp nhất: <mã> | <họ tên> | <doanh số> triệu`.
  - Bẫy 1 (Bằng nhau): dùng `>` nghiêm ngặt cho cao nhất và `<` nghiêm ngặt cho thấp nhất để khi bằng nhau luôn lấy người đứng trước.
  - Bẫy 3 (Bảng rỗng): in `Chưa có nhân viên nào.`.

- **Chức năng 4 — Thống kê (menu phụ `1` hoặc `2`):**
  - Chế độ `1` (Số nhân viên đạt KPI): nhận ngưỡng KPI (`int > 0`), đếm số nhân viên có `sales >= kpi` và in `Đạt KPI <kpi> triệu: <đạt>/<tổng> nhân viên.`.
  - Chế độ `2` (Doanh số trung bình): tính trung bình doanh số, làm tròn 1 chữ số thập phân và đổi dấu chấm thập phân thành dấu phẩy, ví dụ `104,0 triệu`.
  - Bẫy 2: ngưỡng KPI không phải số nguyên dương -> báo lỗi theo docstring, bảng giữ nguyên.
  - Bẫy 3 (Bảng rỗng): in `Chưa có nhân viên nào.`, không chia cho `0`.
  - Bẫy 4 (Menu phụ sai): nhập khác `1`, `2` -> in `Lựa chọn không hợp lệ.`.

- **Chức năng 5 & Bẫy menu chính:**
  - Chọn `5`: in `Đã chốt bảng doanh số. Tạm biệt!.` và dừng.
  - Menu chính sai (`abc`, `7`, `2.5`, rỗng): in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại.

---

### 2. Luồng chương trình (Mã giả)

```text
Khởi tạo staff = make_staff()
Lặp vô hạn:
    In menu chính (1..5)
    Đọc choice = input("Chọn chức năng (1-5): ").strip()
    Nếu choice không thuộc {"1", "2", "3", "4", "5"}:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        Tiếp tục vòng lặp

    Nếu choice == "1":
        Nếu staff rỗng:
            In "Chưa có nhân viên nào."
        Ngược lại:
            In menu phụ (1. Theo thứ tự trong bảng  2. Xếp hạng doanh số)
            Đọc sub = input("Chọn cách xem: ").strip()
            Nếu sub == "1": in lần lượt từng người trong staff
            Ngược lại nếu sub == "2": lấy ranked_staff(staff) và in lần lượt
            Ngược lại: in "Lựa chọn không hợp lệ."

    Nếu choice == "2":
        In menu phụ cập nhật (1. Cộng doanh số  2. Xóa nhân viên)
        Đọc sub = input("Chọn thao tác: ").strip()
        Nếu sub == "1":
            Đọc code, raw_amount; kiểm tra số nguyên dương; gọi add_sales(...)
            In kết quả hoặc "Lỗi: <message>" nếu ValueError
        Ngược lại nếu sub == "2":
            Đọc code; gọi remove_staff(...)
            In kết quả hoặc "Lỗi: <message>" nếu ValueError
        Ngược lại:
            In "Lựa chọn không hợp lệ."

    Nếu choice == "3":
        Nếu staff rỗng:
            In "Chưa có nhân viên nào."
        Ngược lại:
            best, worst = best_and_worst(staff)
            In "Cao nhất: <best>" và "Thấp nhất: <worst>"

    Nếu choice == "4":
        Nếu staff rỗng:
            In "Chưa có nhân viên nào."
        Ngược lại:
            In menu phụ thống kê (1. Số nhân viên đạt KPI  2. Doanh số trung bình)
            Đọc sub = input("Chọn thống kê: ").strip()
            Nếu sub == "1":
                Đọc raw_kpi; kiểm tra số nguyên dương; gọi count_kpi(...)
                In "Đạt KPI <kpi> triệu: <reached>/<total> nhân viên."
            Ngược lại nếu sub == "2":
                Tính avg_str = format_average_sales(staff)
                In "Doanh số trung bình: <avg_str> triệu."
            Ngược lại:
                In "Lựa chọn không hợp lệ."

    Nếu choice == "5":
        In "Đã chốt bảng doanh số. Tạm biệt!."
        Thoát vòng lặp