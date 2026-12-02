import copy

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Đỗ Quốc Hùng", 28],
    ["QT609", "Vũ Mai Lan", 12],
]


def make_passengers():
    """Có sẵn: trả về bản sao danh sách hành khách mẫu."""
    return copy.deepcopy(SAMPLE_PASSENGERS)


def normalize_and_validate_code(code):
    """Chuẩn hóa mã đặt chỗ (chữ hoa, bỏ khoảng trắng hai đầu) và kiểm tra 2 chữ cái + 3 chữ số."""
    if not isinstance(code, str):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số.")

    cleaned = code.strip().upper()
    if len(cleaned) != 5:
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số.")

    prefix = cleaned[:2]
    suffix = cleaned[2:]
    if not (prefix.isalpha() and prefix.isascii() and suffix.isdigit()):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số.")

    return cleaned


def validate_baggage(baggage_kg):
    """Kiểm tra hành lý ký gửi là số nguyên từ 0 đến 40."""
    if isinstance(baggage_kg, bool) or not isinstance(baggage_kg, int):
        raise ValueError("Hành lý ký gửi phải là số nguyên từ 0 đến 40.")
    if not (0 <= baggage_kg <= 40):
        raise ValueError("Hành lý ký gửi phải là số nguyên từ 0 đến 40.")
    return baggage_kg


def check_in(passengers, code, full_name, baggage_kg):
    """Chèn hành khách mới vào đúng vị trí tăng dần theo mã đặt chỗ.

    Trả về tuple (position_1_based, total_passengers).

    Ngoại lệ ValueError:
    - "Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số."
    - "Mã đặt chỗ đã tồn tại."
    - "Họ tên không được để trống."
    - "Hành lý ký gửi phải là số nguyên từ 0 đến 40."
    """
    normalized_code = normalize_and_validate_code(code)

    if not isinstance(full_name, str) or not full_name.strip():
        raise ValueError("Họ tên không được để trống.")

    valid_baggage = validate_baggage(baggage_kg)

   
    insert_index = 0
    for passenger in passengers:
        existing_code = passenger[0]
        if existing_code == normalized_code:
            raise ValueError("Mã đặt chỗ đã tồn tại.")
        if existing_code < normalized_code:
            insert_index += 1
        else:
            break

    new_record = [normalized_code, full_name.strip(), valid_baggage]
    
    passengers.insert(insert_index, new_record)
    return insert_index + 1, len(passengers)


def search_sequential(passengers, code):
    """Tìm tuần tự từ đầu danh sách; trả về (passenger_or_none, comparisons)."""
    target_code = normalize_and_validate_code(code)
    comparisons = 0

    for passenger in passengers:
        comparisons += 1
        if passenger[0] == target_code:
            return passenger, comparisons

    return None, comparisons


def search_early_stop(passengers, code):
    """Tìm trên danh sách đã xếp tăng dần, dừng ngay khi gặp mã lớn hơn mã cần tìm."""
    target_code = normalize_and_validate_code(code)
    comparisons = 0

    for passenger in passengers:
        comparisons += 1
        current_code = passenger[0]
        if current_code == target_code:
            return passenger, comparisons
       
        if current_code > target_code:
            return None, comparisons

    return None, comparisons


def baggage_stats(passengers):
    """Tính tổng kg hành lý và số hành khách vượt 20 kg với bộ nhớ phụ O(1)."""
    total_kg = 0
    over_20_count = 0

    for passenger in passengers:
        kg = passenger[2]
        total_kg += kg
        if kg > 20:
            over_20_count += 1

    return total_kg, over_20_count