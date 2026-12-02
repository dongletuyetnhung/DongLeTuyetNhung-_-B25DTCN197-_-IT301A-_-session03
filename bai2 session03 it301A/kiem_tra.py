import subprocess
import sys

from kho_sach import (
    add_book,
    add_stock,
    make_books,
    sell_book,
    summarize_stock,
    top_stock_books,
)


def run_tests():
   
    books = make_books()
    snapshot = make_books()
    total_books, total_qty, total_value = summarize_stock(books)
    assert total_books == 5
    assert total_qty == 74
    assert total_value == 6666000

    
    top3 = top_stock_books(books, 3)
    assert [b[0] for b in top3] == ["FB002", "FB004", "FB001"]
    assert books == snapshot

   
    updated = add_stock(books, "  fb005 ", 6)
    assert updated[2] == 10

   
    new_book = add_book(books, "fb006", "  Hai Số Phận ", 135000, 20)
    assert new_book == ["FB006", "Hai Số Phận", 20, 135000]
    assert len(books) == 6

    for bad_call, expected_msg in [
        (lambda: add_book(books, "   ", "Sách A", 50000, 5), "Mã sách không được để trống."),
        (lambda: add_book(books, "fb001", "Sách A", 50000, 5), "Mã sách đã tồn tại."),
        (lambda: add_book(books, "FB009", "  ", 50000, 5), "Tên sách không được để trống."),
    ]:
        try:
            bad_call()
            assert False, f"Ky vong ValueError: {expected_msg}"
        except ValueError as err:
            assert str(err) == expected_msg

    
    sold_exact = sell_book(books, "FB005", 10)
    assert sold_exact[2] == 0

    try:
        sell_book(books, "FB005", 1)
        assert False, "Ky vong loi ban qua ton"
    except ValueError as err:
        assert str(err) == "Không đủ sách: còn 0 cuốn."
    assert books[4][2] == 0

    
    for bad_qty in [0, -2, 2.5, "abc"]:
        try:
            sell_book(books, "FB001", bad_qty)
            assert False, f"Ky vong loi so luong {bad_qty}"
        except ValueError as err:
            assert str(err) == "Số lượng phải là số nguyên dương."

    
    inputs = "\n".join(
        [
            "abc",
            "4",
            "2",
            "fb005",
            "6",
            "2",
            "FB006",
            "Hai Số Phận",
            "135000",
            "20",
            "3",
            "FB999",
            "1",
            "3",
            "FB005",
            "999",
            "1",
            "5",
        ]
    ) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=inputs,
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
    )
    out = proc.stdout
    assert "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." in out
    assert "Top 3 sách tồn nhiều nhất:" in out
    assert "Đã cộng thêm sách. Tồn mới: 10." in out
    assert "Đã thêm sách mới FB006. Kho có 6 đầu sách." in out
    assert "Lỗi: Mã sách FB999 không có trong kho." in out
    assert "Lỗi: Không đủ sách: còn 10 cuốn." in out
    assert "Đã đóng sổ kho. Hẹn gặp lại!" in out

    print("Tat ca 7 muc kiem tra deu dat!")


if __name__ == "__main__":
    run_tests()