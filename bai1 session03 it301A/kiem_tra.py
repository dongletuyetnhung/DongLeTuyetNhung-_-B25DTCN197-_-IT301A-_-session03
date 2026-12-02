import subprocess
import sys

from don_hang import add_order, count_by_district, find_order, make_orders


def run_tests():
   
    orders = make_orders()
    assert len(orders) == 5

   
    added = add_order(orders, "  gh1006 ", "  Vũ Minh Đức  ", "  Cầu Giấy ", 120000)
    assert added == ["GH1006", "Vũ Minh Đức", "Cầu Giấy", 120000]
    assert len(orders) == 6

    
    before_len = len(orders)
    for bad_args, expected_msg in [
        (("", "A", "Cầu Giấy", 1000), "Mã đơn không được để trống."),
        (("   ", "A", "Cầu Giấy", 1000), "Mã đơn không được để trống."),
        (("gh1001", "A", "Cầu Giấy", 1000), "Mã đơn đã tồn tại."),
        (("GH1007", "   ", "Cầu Giấy", 1000), "Người nhận không được để trống."),
        (("GH1007", "A", "  ", 1000), "Quận không được để trống."),
        (("GH1007", "A", "Cầu Giấy", -5000), "Tiền thu hộ phải là số nguyên không âm."),
        (("GH1007", "A", "Cầu Giấy", 12.5), "Tiền thu hộ phải là số nguyên không âm."),
        (("GH1007", "A", "Cầu Giấy", "abc"), "Tiền thu hộ phải là số nguyên không âm."),
    ]:
        try:
            add_order(orders, *bad_args)
            assert False, f"Ky vong ValueError cho {bad_args}"
        except ValueError as err:
            assert str(err) == expected_msg
    assert len(orders) == before_len

   
    found_first, comp_first = find_order(orders, "GH1001")
    assert found_first is not None and found_first[0] == "GH1001" and comp_first == 1

    found_mid, comp_mid = find_order(orders, "  gh1003 ")
    assert found_mid is not None and found_mid[0] == "GH1003" and comp_mid == 3

    found_last, comp_last = find_order(orders, "GH1006")
    assert found_last is not None and found_last[0] == "GH1006" and comp_last == 6

   
    not_found, comp_missing = find_order(orders, "GH9999")
    assert not_found is None and comp_missing == len(orders)

   
    assert count_by_district(orders, "cầu giấy") == 2
    assert count_by_district(orders, "ĐỐNG ĐA") == 1
    assert count_by_district(orders, "Tây Hồ") == 0

    
    total_cod = sum(item[3] for item in orders)
    assert total_cod == 2269000

    
    simulated_inputs = "\n".join(
        [
            "abc",
            "7",
            "2.5",
            "",
            "1",
            "2",
            "gh1001",
            "Nguyễn Văn X",
            "Cầu Giấy",
            "10000",
            "3",
            "  gh1003 ",
            "3",
            "GH9999",
            "4",
            "cầu giấy",
            "5",
        ]
    ) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=simulated_inputs,
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
    )
    output = proc.stdout
    assert "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." in output
    assert "Lỗi: Mã đơn đã tồn tại." in output
    assert "Tìm thấy: GH1003 | Lê Minh Châu | Hà Đông | 1.250.000đ (đã so sánh 3 mã)." in output
    assert "Không tìm thấy đơn GH9999 (đã so sánh 5 mã)." in output
    assert "Quận cầu giấy có 2 đơn." in output
    assert "Đã lưu ca làm việc. Tạm biệt!" in output

    print("Tat ca 8 muc kiem tra deu dat!")


if __name__ == "__main__":
    run_tests()