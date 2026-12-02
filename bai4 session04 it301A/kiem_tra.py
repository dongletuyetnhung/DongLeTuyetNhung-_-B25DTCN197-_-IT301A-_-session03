import subprocess
import sys

from doanh_so import (
    add_sales,
    average_sales_text,
    best_and_worst,
    count_kpi,
    make_staff,
    ranked_staff,
    remove_staff,
)


def run_tests():
    
    staff = make_staff()
    snapshot = make_staff()
    ranked = ranked_staff(staff)
    assert [p[0] for p in ranked] == ["NV03", "NV01", "NV02", "NV04", "NV05"]
    assert staff == snapshot

    best, worst = best_and_worst(staff)
    assert best[0] == "NV03" and best[2] == 150
    assert worst[0] == "NV05" and worst[2] == 60

    equal_list = [
        ["A1", "Người A1", 100],
        ["A2", "Người A2", 100],
        ["A3", "Người A3", 50],
        ["A4", "Người A4", 50],
    ]
    b_eq, w_eq = best_and_worst(equal_list)
    assert b_eq[0] == "A1" and w_eq[0] == "A3"

    
    updated = add_sales(staff, "nv05", 20)
    assert updated[2] == 80

    for bad_fn, expected_msg in [
        (lambda: add_sales(staff, "NV99", 10), "Không có nhân viên NV99."),
        (lambda: add_sales(staff, "NV01", 0), "Doanh số phải là số nguyên dương."),
        (lambda: add_sales(staff, "NV01", -5), "Doanh số phải là số nguyên dương."),
        (lambda: add_sales(staff, "NV01", "abc"), "Doanh số phải là số nguyên dương."),
    ]:
        try:
            bad_fn()
            assert False, f"Ky vong ValueError: {expected_msg}"
        except ValueError as err:
            assert str(err) == expected_msg

    
    removed = remove_staff(staff, "NV02")
    assert removed[0] == "NV02" and len(staff) == 4

  
    reached, total = count_kpi(make_staff(), 100)
    assert (reached, total) == (2, 5)
    assert average_sales_text(make_staff()) == "104,0"

    try:
        count_kpi(staff, 0)
        assert False, "Ky vong loi nguong KPI"
    except ValueError as err:
        assert str(err) == "Ngưỡng KPI phải là số nguyên dương."

   
    empty = []
    for code in ["NV01", "NV02", "NV03", "NV04", "NV05"]:
        remove_staff(empty, code)
    assert empty == []
    assert best_and_worst(empty) == (None, None)
    assert average_sales_text(empty) is None

  
    assert best_and_worst(make_staff())[0][0] == "NV03"

  
    inputs = "\n".join(
        [
            "sai",
            "1",
            "2",
            "3",
            "2",
            "1",
            "NV99",
            "10",
            "2",
            "1",
            "NV01",
            "-3",
            "4",
            "1",
            "100",
            "2",
            "2",
            "NV01",
            "2",
            "2",
            "NV02",
            "2",
            "2",
            "NV03",
            "2",
            "2",
            "NV04",
            "2",
            "2",
            "NV05",
            "1",
            "3",
            "4",
            "2",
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
    assert "Lựa chọn không hợp lệ." in out
    assert "Lỗi: Không có nhân viên NV99." in out
    assert "Lỗi: Doanh số phải là số nguyên dương." in out
    assert "Đạt KPI 100 triệu: 2/5 nhân viên." in out
    assert out.count("Chưa có nhân viên nào.") >= 3
    assert "Đã chốt bảng doanh số. Tạm biệt!." in out

    print("Tat ca 7 muc kiem tra deu dat!")


if __name__ == "__main__":
    run_tests()