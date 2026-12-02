import copy

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn: trả về bản sao danh sách đơn mẫu để không làm hỏng SAMPLE_ORDERS."""
    return copy.deepcopy(SAMPLE_ORDERS)


def format_vnd(amount):
    """Định dạng số tiền nguyên theo kiểu Việt Nam, ví dụ 350000 -> 350.000đ."""
    formatted = f"{amount:,}".replace(",", ".")
    return f"{formatted}đ"


def add_order(orders, code, recipient, district, cod):
    """Thêm đơn mới vào cuối danh sách orders sau khi kiểm tra tính hợp lệ.

    Ngoại lệ ValueError với các thông báo:
    - "Mã đơn không được để trống."
    - "Mã đơn đã tồn tại."
    - "Người nhận không được để trống."
    - "Quận không được để trống."
    - "Tiền thu hộ phải là số nguyên không âm."
    """
    if not isinstance(code, str) or not code.strip():
        raise ValueError("Mã đơn không được để trống.")

    normalized_code = code.strip().upper()
    
    for existing in orders:
        if str(existing[0]).strip().upper() == normalized_code:
            raise ValueError("Mã đơn đã tồn tại.")

    if not isinstance(recipient, str) or not recipient.strip():
        raise ValueError("Người nhận không được để trống.")

    if not isinstance(district, str) or not district.strip():
        raise ValueError("Quận không được để trống.")

    if isinstance(cod, bool) or not isinstance(cod, int) or cod < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

    new_order = [
        normalized_code,
        recipient.strip(),
        district.strip(),
        cod,
    ]
    orders.append(new_order)
    return new_order


def find_order(orders, code):
    """Tìm đơn theo mã từ đầu danh sách, dừng ngay khi thấy.

    Trả về tuple (order_or_none, comparisons).
    """
    target_code = code.strip().upper() if isinstance(code, str) else ""
    comparisons = 0

   
    for order in orders:
        comparisons += 1
        current_code = str(order[0]).strip().upper()
        if current_code == target_code:
            return order, comparisons

    return None, comparisons


def count_by_district(orders, district):
    """Đếm số đơn thuộc quận chỉ định (không phân biệt hoa thường)."""
    target_district = district.strip().casefold() if isinstance(district, str) else ""
    if not target_district:
        return 0

    count = 0
   
    for order in orders:
        order_district = str(order[2]).strip().casefold()
        if order_district == target_district:
            count += 1

    return count


def summarize_orders(orders):
    """Trả về (số lượng đơn, tổng tiền thu hộ)."""
    total_cod = 0
    
    for order in orders:
        total_cod += order[3]
    return len(orders), total_cod