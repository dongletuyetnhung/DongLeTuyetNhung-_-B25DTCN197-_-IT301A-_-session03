import subprocess
import sys

from check_in import (
    baggage_stats,
    check_in,
    make_passengers,
    search_early_stop,
    search_sequential,
)


def run_tests():
   
    passengers = make_passengers()
    assert len(passengers) == 6
    assert [p[0] for p in passengers] == ["AB123", "BK207", "CK310", "DN452", "HV518", "QT609"]

    for bad_code in ["A1234", "AB12", "", "123AB", "ABC123"]:
        try:
            check_in(passengers, bad_code, "Nguyễn Văn Test", 10)
            assert False, f"Ky vong loi ma {bad_code}"
        except ValueError as err:
            assert str(err) == "Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số."

    
    for args, expected_msg in [
        (("dn452", "Tên Mới", 10), "Mã đặt chỗ đã tồn tại."),
        (("EM700", "   ", 10), "Họ tên không được để trống."),
        (("EM700", "Trần Văn E", -1), "Hành lý ký gửi phải là số nguyên từ 0 đến 40."),
        (("EM700", "Trần Văn E", 41), "Hành lý ký gửi phải là số nguyên từ 0 đến 40."),
        (("EM700", "Trần Văn E", True), "Hành lý ký gửi phải là số nguyên từ 0 đến 40."),
        (("EM700", "Trần Văn E", 12.5), "Hành lý ký gửi phải là số nguyên từ 0 đến 40."),
    ]:
        try:
            check_in(passengers, *args)
            assert False, f"Ky vong loi cho {args}"
        except ValueError as err:
            assert str(err) == expected_msg
    assert len(passengers) == 6

   
    pos_first, total_1 = check_in(passengers, "aa100", "Khách Đầu", 5)
    assert (pos_first, total_1) == (1, 7)
    assert passengers[0][0] == "AA100"

    pos_last, total_2 = check_in(passengers, "zz999", "Khách Cuối", 30)
    assert (pos_last, total_2) == (8, 8)
    assert passengers[-1][0] == "ZZ999"

    
    base = make_passengers()
    seq_dn, comp_seq_dn = search_sequential(base, "DN452")
    early_dn, comp_early_dn = search_early_stop(base, "DN452")
    assert seq_dn is not None and early_dn is not None
    assert comp_seq_dn == 4 and comp_early_dn == 4

    seq_ca, comp_seq_ca = search_sequential(base, "CA000")
    early_ca, comp_early_ca = search_early_stop(base, "CA000")
    assert seq_ca is None and early_ca is None
    assert comp_seq_ca == 6 and comp_early_ca == 3

   
    total_kg, over_20 = baggage_stats(base)
    assert total_kg == 15 + 23 + 7 + 20 + 28 + 12
    assert over_20 == 2

    assert [p[0] for p in base[:3]] == ["AB123", "BK207", "CK310"]
    assert [p[0] for p in base[-2:]] == ["HV518", "QT609"]

   
    script_inputs = "\n".join(
        [
            "sai",
            "1",
            "2",
            "Số khách: abc",
            "1",
            "2",
            "2",
            "3",
            "3",
            "1",
            "DN452",
            "3",
            "2",
            "CA000",
            "2",
            "A1234",
            "Nguyễn Văn X",
            "10",
            "4",
            "5",
        ]
    ) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=script_inputs,
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
    )
    out = proc.stdout
    assert "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." in out
    assert "Lỗi: Số hành khách phải là số nguyên dương." in out
    assert "Tìm tuần tự: DN452 | Phạm Ngọc Dung | 20 kg (so sánh 4 mã)." in out
    assert "Tìm có dừng sớm: không có CA000 (so sánh 3 mã)." in out
    assert "Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số." in out
    assert "Đóng quầy check-in. Chúc chuyến bay tốt đẹp!." in out

    print("Tat ca 8 muc kiem tra deu dat!")


if __name__ == "__main__":
    run_tests()