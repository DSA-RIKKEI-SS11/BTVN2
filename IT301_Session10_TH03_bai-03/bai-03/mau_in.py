from typing import Optional


class Node:
    """Nút của ngăn xếp liên kết đơn."""

    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class LinkedStack:
    """Ngăn xếp cài đặt bằng danh sách liên kết đơn."""

    def __init__(self):
        self._top: Optional[Node] = None
        self._size: int = 0

    def is_empty(self) -> bool:
        return self._top is None

    def push(self, item) -> None:
        self._top = Node(item, self._top)
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Ngăn xếp rỗng")
        data = self._top.data
        self._top = self._top.next
        self._size -= 1
        return data

    def peek(self):
        if self.is_empty():
            return None
        return self._top.data

    def __len__(self) -> int:
        return self._size


def clean(text: str) -> str:
    """Bỏ khoảng trắng thừa ở hai đầu chuỗi."""
    return text.strip()


def make_templates() -> list[str]:
    """Trả về danh sách các mẫu in hóa đơn mặc định ban đầu."""
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}',
    ]


def check_template(raw_text: str) -> tuple[bool, str]:
    """
    Kiểm tra tính hợp lệ của dấu ngoặc trong mẫu in hóa đơn.
    Vị trí ký tự đếm từ 1 trên chuỗi đã qua clean().
    Trả về (True, "") nếu hợp lệ, hoặc (False, thong_bao_loi) cho lỗi đầu tiên:
      1. Ngoặc đóng không có ngoặc mở:
         "Vị trí {pos}: dấu '{ch}' không có ngoặc mở tương ứng"
      2. Ngoặc đóng không khớp ngoặc mở:
         "Vị trí {pos}: dấu '{ch}' không khớp với '{open_ch}' ở vị trí {open_pos}"
      3. Dấu nháy kép chưa được đóng:
         "Vị trí {quote_pos}: dấu nháy kép chưa được đóng"
      4. Dấu ngoặc mở chưa được đóng (ngoặc mở gần cuối nhất):
         "Vị trí {open_pos}: dấu '{open_ch}' chưa được đóng"
    """
    text = clean(raw_text)
    if not text:
        return False, "Mẫu in không được để trống"
    if len(text) > 200:
        return False, "Mẫu in vượt quá 200 ký tự"

    stack = LinkedStack()
    pairs = {")": "(", "]": "[", "}": "{"}
    open_brackets = set("([{")
    close_brackets = set(")]}")

    in_quote = False
    quote_pos = 0

    for idx, ch in enumerate(text, start=1):
        if ch == '"':
            if not in_quote:
                in_quote = True
                quote_pos = idx
            else:
                in_quote = False
                quote_pos = 0
            continue

        # Bỏ qua mọi dấu ngoặc bên trong cặp dấu nháy kép
        if in_quote:
            continue

        if ch in open_brackets:
            stack.push((ch, idx))
        elif ch in close_brackets:
            if stack.is_empty():
                return False, f"Vị trí {idx}: dấu '{ch}' không có ngoặc mở tương ứng"
            open_ch, open_pos = stack.pop()
            if pairs[ch] != open_ch:
                return (
                    False,
                    f"Vị trí {idx}: dấu '{ch}' không khớp với '{open_ch}' ở vị trí {open_pos}",
                )

    if in_quote:
        return False, f"Vị trí {quote_pos}: dấu nháy kép chưa được đóng"

    if not stack.is_empty():
        open_ch, open_pos = stack.pop()
        return False, f"Vị trí {open_pos}: dấu '{open_ch}' chưa được đóng"

    return True, ""


def add_template(templates: list[str], raw_text: str) -> tuple[bool, str]:
    """Thêm mẫu mới vào danh sách nếu hợp lệ."""
    cleaned = clean(raw_text)
    ok, msg = check_template(cleaned)
    if not ok:
        return False, msg
    templates.append(cleaned)
    return True, "Đã thêm mẫu in thành công"
