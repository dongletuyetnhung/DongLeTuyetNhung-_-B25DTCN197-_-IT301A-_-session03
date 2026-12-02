import copy

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn: trả về bản sao danh sách nhân viên mẫu."""
    return copy.deepcopy(SAMPLE_STAFF)


def validate_positive_int(value, label="Doanh số"):
    """Kiểm tra giá trị là số nguyên dương; sai thì báo ValueError."""
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{label} phải là số nguyên dương.")
    return value


def find_staff_index(staff, code):
    """Tìm chỉ số nhân viên theo mã (không phân biệt hoa thường, bỏ khoảng trắng)."""
    target = code.strip().upper() if isinstance(code, str) else ""
    if not target:
        return -1

   
    for idx, person in enumerate(staff):
        if str(person[0]).strip().upper() == target:
            return idx
    return -1


def ranked_staff(staff):
    """Trả về danh sách nhân viên xếp doanh số giảm dần, bằng nhau giữ thứ tự bảng gốc."""
   
    return sorted(staff, key=lambda person: -person[2])


def add_sales(staff, code, amount):
    """Cộng doanh số đơn mới cho nhân viên có mã code.

    Ngoại lệ ValueError:
    - "Doanh số phải là số nguyên dương."
    - "Không có nhân viên <MÃ>."
    """
    validate_positive_int(amount, "Doanh số")
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    idx = find_staff_index(staff, normalized_code)
    if idx == -1:
        raise ValueError(f"Không có nhân viên {normalized_code}.")

    staff[idx][2] += amount
    return staff[idx]


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc theo mã code.

    Ngoại lệ ValueError:
    - "Không có nhân viên <MÃ>."
    """
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    idx = find_staff_index(staff, normalized_code)
    if idx == -1:
        raise ValueError(f"Không có nhân viên {normalized_code}.")

    return staff.pop(idx)


def best_and_worst(staff):
    """Tìm đồng thời nhân viên doanh số cao nhất và thấp nhất trong một vòng lặp.

    Không sắp xếp, không dùng max() hoặc min(). Bằng nhau lấy người đứng trước.
    """
    if not staff:
        return None, None

    best = staff[0]
    worst = staff[0]

   
    for person in staff[1:]:
        if person[2] > best[2]:
            best = person
        if person[2] < worst[2]:
            worst = person

    return best, worst


def count_kpi(staff, kpi_threshold):
    """Đếm số nhân viên có doanh số >= kpi_threshold.

    Ngoại lệ ValueError:
    - "Ngưỡng KPI phải là số nguyên dương."
    """
    validate_positive_int(kpi_threshold, "Ngưỡng KPI")
    reached = 0
    for person in staff:
        if person[2] >= kpi_threshold:
            reached += 1
    return reached, len(staff)


def average_sales_text(staff):
    """Tính doanh số trung bình (1 chữ số thập phân, dấu phẩy), ví dụ '104,0'."""
    if not staff:
        return None

    total = 0
    for person in staff:
        total += person[2]

    avg = total / len(staff)
    return f"{avg:.1f}".replace(".", ",")