import subprocess
import sys
from mau_in import LinkedStack, make_templates, check_template, add_template


def test_muc_1_linked_stack():
    st = LinkedStack()
    assert st.is_empty() is True
    assert st.peek() is None
    st.push(("(", 1))
    st.push(("[", 2))
    assert len(st) == 2
    assert st.peek() == ("[", 2)
    assert st.pop() == ("[", 2)
    assert st.pop() == ("(", 1)
    assert st.is_empty() is True
    print("[PASS] Mục 1: LinkedStack hoạt động chính xác")


def test_muc_2_valid_templates():
    templates = make_templates()
    assert len(templates) == 3
    for tpl in templates:
        ok, msg = check_template(tpl)
        assert ok is True and msg == "", f"Mẫu mặc định lỗi: {tpl} -> {msg}"
    assert check_template('  "{" "}"  ') == (True, "")
    print("[PASS] Mục 2: Các mẫu hợp lệ & ngoặc trong nháy kép")


def test_muc_3_edge_cases_errors():
    # Bẫy 1: ([)]
    ok, msg = check_template("([)]")
    assert ok is False and msg == "Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2"

    # Bẫy 2: nháy kép chưa đóng
    ok, msg = check_template('Đơn "chưa đóng {abc}')
    assert ok is False and msg == "Vị trí 5: dấu nháy kép chưa được đóng"

    # Bẫy 3: lỗi đầu tiên a)(
    ok, msg = check_template("a)(")
    assert ok is False and msg == "Vị trí 2: dấu ')' không có ngoặc mở tương ứng"

    # Bẫy 4: còn nhiều ngoặc mở {[(
    ok, msg = check_template("{[(")
    assert ok is False and msg == "Vị trí 3: dấu '(' chưa được đóng"

    # Ví dụ trong đề
    ok, msg = check_template("Tổng: {tong_tien")
    assert ok is False and msg == "Vị trí 7: dấu '{' chưa được đóng"

    ok, msg = check_template("Giảm (10%]")
    assert ok is False and msg == "Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6"

    # Bẫy 5: trống & > 200 ký tự
    assert check_template("   ")[0] is False
    assert check_template("a" * 201)[0] is False
    print("[PASS] Mục 3: Đạt toàn bộ 5 bẫy dữ liệu và thông báo lỗi")


def test_muc_4_add_template():
    tpls = make_templates()
    ok1, _ = add_template(tpls, "Giảm (10%]")
    assert ok1 is False and len(tpls) == 3
    ok2, _ = add_template(tpls, "  Mã giảm: [voucher]  ")
    assert ok2 is True and len(tpls) == 4 and tpls[-1] == "Mã giảm: [voucher]"
    print("[PASS] Mục 4: Thêm mẫu chỉ lưu khi hợp lệ")


def test_muc_5_cli_end_to_end():
    inputs = "\n".join([
        "1",
        "3", "2", "Tổng: {tong_tien",
        "3", "2", "Giảm (10%]",
        "3", "1", "Phí ship)",
        "3", "9",
        "2", "([)]",
        "2", "Bàn: {so_ban}",
        "1",
        "9",
        "4",
        ""
    ])
    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=inputs,
        text=True,
        capture_output=True,
        timeout=5,
    )
    assert proc.returncode == 0
    out = proc.stdout
    assert "Vị trí 7: dấu '{' chưa được đóng" in out
    assert "Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6" in out
    assert "Không hợp lệ" in out
    assert "Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2" in out
    assert "4. Bàn: {so_ban}" in out
    print("[PASS] Mục 5: Chạy end-to-end main.py thành công, không crash")


if __name__ == "__main__":
    test_muc_1_linked_stack()
    test_muc_2_valid_templates()
    test_muc_3_edge_cases_errors()
    test_muc_4_add_template()
    test_muc_5_cli_end_to_end()
    print("\n>>> TẤT CẢ 5 MỤC KIỂM TRA ĐỀU ĐẠT! <<<")
