import copy
SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    """Có sẵn: trả về bản sao danh sách sách mẫu để không làm hỏng SAMPLE_BOOKS."""
    return copy.deepcopy(SAMPLE_BOOKS)


def format_vnd(amount):
    """Định dạng số tiền nguyên sang dạng 86.000đ."""
    formatted = f"{amount:,}".replace(",", ".")
    return f"{formatted}đ"


def validate_positive_int(value, label="Số lượng"):
    """Kiểm tra giá trị là số nguyên dương; sai thì báo ValueError."""
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{label} phải là số nguyên dương.")
    return value


def find_book_index(books, code):
    """Tìm chỉ số đầu sách theo mã (không phân biệt hoa thường, bỏ khoảng trắng)."""
    target = code.strip().upper() if isinstance(code, str) else ""
    if not target:
        return -1

   
    for idx, book in enumerate(books):
        if str(book[0]).strip().upper() == target:
            return idx
    return -1


def add_stock(books, code, quantity):
    """Cộng dồn số lượng nhập thêm cho đầu sách đã có trong kho.

    Ngoại lệ ValueError:
    - "Số lượng phải là số nguyên dương."
    - "Mã sách <MÃ> không có trong kho."
    """
    validate_positive_int(quantity, "Số lượng")
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    idx = find_book_index(books, normalized_code)
    if idx == -1:
        raise ValueError(f"Mã sách {normalized_code} không có trong kho.")

    books[idx][2] += quantity
    return books[idx]


def add_book(books, code, title, price, quantity):
    """Thêm đầu sách mới vào cuối danh sách kho.

    Ngoại lệ ValueError:
    - "Mã sách không được để trống."
    - "Mã sách đã tồn tại."
    - "Tên sách không được để trống."
    - "Giá bán phải là số nguyên dương."
    - "Số lượng phải là số nguyên dương."
    """
    if not isinstance(code, str) or not code.strip():
        raise ValueError("Mã sách không được để trống.")

    normalized_code = code.strip().upper()
    if find_book_index(books, normalized_code) != -1:
        raise ValueError("Mã sách đã tồn tại.")

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Tên sách không được để trống.")

    validate_positive_int(price, "Giá bán")
    validate_positive_int(quantity, "Số lượng")

    new_book = [
        normalized_code,
        title.strip(),
        quantity,
        price,
    ]
    books.append(new_book)
    return new_book


def sell_book(books, code, quantity):
    """Bán sách: trừ tồn kho nếu đủ số lượng.

    Ngoại lệ ValueError:
    - "Số lượng phải là số nguyên dương."
    - "Mã sách <MÃ> không có trong kho."
    - "Không đủ sách: còn <n> cuốn."
    """
    validate_positive_int(quantity, "Số lượng")
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    idx = find_book_index(books, normalized_code)
    if idx == -1:
        raise ValueError(f"Mã sách {normalized_code} không có trong kho.")

    current_qty = books[idx][2]
    if quantity > current_qty:
        raise ValueError(f"Không đủ sách: còn {current_qty} cuốn.")

    books[idx][2] = current_qty - quantity
    return books[idx]


def top_stock_books(books, top_k=3):
    """Trả về top_k đầu sách có số tồn nhiều nhất; tồn bằng nhau giữ thứ tự trong kho.

    Không làm thay đổi thứ tự của danh sách books ban đầu.
    """
    if top_k <= 0 or not books:
        return []

    
    indexed = list(enumerate(books))
    indexed.sort(key=lambda pair: (-pair[1][2], pair[0]))
    return [pair[1] for pair in indexed[:top_k]]


def summarize_stock(books):
    """Trả về (số đầu sách, tổng số cuốn tồn, tổng trị giá tồn kho)."""
    total_books = len(books)
    total_qty = 0
    total_value = 0

   
    for book in books:
        qty = book[2]
        price = book[3]
        total_qty += qty
        total_value += qty * price

    return total_books, total_qty, total_value