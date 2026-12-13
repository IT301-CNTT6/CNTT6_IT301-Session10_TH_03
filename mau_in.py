
PAIRS = {")": "(", "]": "[", "}": "{"}


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedStack:
    """Ngăn xếp cài bằng danh sách liên kết: đỉnh là head."""

    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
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
    stack = LinkedStack()
    quote = False
    quote_pos = 0

    for i, c in enumerate(text):
        pos = i + 1

        # Đang ở trong dấu nháy kép
        if quote:
            if c == '"':
                quote = False
            continue

        # Mở hoặc đóng dấu nháy kép
        if c == '"':
            quote = True
            quote_pos = pos
            continue

        # Gặp dấu ngoặc mở
        if c in "([{":
            stack.push((c, pos))

        # Gặp dấu ngoặc đóng
        elif c in ")]}":
            if stack.is_empty():
                return f"Vị trí {pos}: dấu '{c}' không có dấu mở"

            opening, opening_pos = stack.pop()

            if opening != PAIRS[c]:
                return f"Vị trí {pos}: dấu '{c}' không khớp với '{opening}' ở vị trí {opening_pos}"

    # Kiểm tra dấu nháy kép chưa đóng
    if quote:
        return f"Vị trí {quote_pos}: dấu nháy kép chưa được đóng"

    # Kiểm tra ngoặc mở chưa đóng
    if not stack.is_empty():
        opening, opening_pos = stack.peek()
        return f"Vị trí {opening_pos}: dấu '{opening}' chưa được đóng"

    return None


def is_balanced(text):
    return check_template(text) is None


def clean(text):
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
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}'
    ]
    