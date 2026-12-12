"""Nghiệp vụ kiểm tra mẫu in hóa đơn trên Sapo.

Các cặp ngoặc phải đóng đúng thứ tự; ngoặc trong vùng "..." được xem là chữ.
Việc kiểm tra ngoặc dùng LinkedStack, không dùng list Python làm ngăn xếp.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedStack:
    """Ngăn xếp liên kết đơn, với head làm đỉnh."""

    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size


def check_template(text):
    """Trả None nếu hợp lệ, nếu không trả thông báo lỗi đầu tiên (vị trí tính từ 1)."""
    stack = LinkedStack()
    quote_position = None

    for position, char in enumerate(text, start=1):
        if char == '"':
            if quote_position is None:
                quote_position = position
            else:
                quote_position = None
            continue

        if quote_position is not None:
            continue

        if char in "([{":
            stack.push((char, position))
        elif char in ")]}":
            if stack.is_empty():
                return f"Vị trí {position}: dấu '{char}' không có dấu mở"
            opening, opening_position = stack.pop()
            if opening != PAIRS[char]:
                return (
                    f"Vị trí {position}: dấu '{char}' không khớp với "
                    f"'{opening}' ở vị trí {opening_position}"
                )

    if quote_position is not None:
        return f"Vị trí {quote_position}: dấu nháy kép chưa được đóng"
    if not stack.is_empty():
        opening, opening_position = stack.peek()
        return f"Vị trí {opening_position}: dấu '{opening}' chưa được đóng"
    return None


def is_balanced(text):
    return check_template(text) is None


def clean(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu; mẫu phải dài từ 1 đến 200 ký tự."""
    text = text.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("Mẫu in phải có từ 1 đến 200 ký tự")
    return text


def add_template(templates, text):
    text = clean(text)
    error = check_template(text)
    if error is not None:
        raise ValueError(error)
    templates.append(text)
    return text


def make_templates():
    """Có sẵn. Các mẫu đang dùng."""
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}',
    ]
