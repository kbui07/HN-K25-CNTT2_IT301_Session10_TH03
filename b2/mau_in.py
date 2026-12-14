
"""
Nghiệp vụ kiểm tra mẫu in hóa đơn trên Sapo.

Sử dụng LinkedStack để kiểm tra các cặp ngoặc.
Phần nằm trong dấu nháy kép được bỏ qua.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedStack:
    """Ngăn xếp cài bằng danh sách liên kết."""

    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        """Thêm phần tử vào đỉnh ngăn xếp."""
        new_node = Node(value, self.head)
        self.head = new_node
        self._size += 1

    def pop(self):
        """Lấy phần tử ở đỉnh ngăn xếp."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        """Xem phần tử ở đỉnh ngăn xếp."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        return self.head.value

    def is_empty(self):
        """Kiểm tra ngăn xếp rỗng."""
        return self.head is None

    def size(self):
        """Trả về số phần tử."""
        return self._size


def check_template(text):
    """
    Kiểm tra mẫu in.

    Hợp lệ trả None.
    Không hợp lệ trả thông báo lỗi đầu tiên kèm vị trí.
    """

    stack = LinkedStack()
    in_quote = False
    quote_position = 0

    for index, char in enumerate(text):
        position = index + 1

        # Xử lý dấu nháy kép.
        if char == '"':
            if in_quote:
                in_quote = False
            else:
                in_quote = True
                quote_position = position

            continue

        # Bỏ qua ký tự bên trong nháy kép.
        if in_quote:
            continue

        # Gặp ngoặc mở.
        if char in "([{":
            stack.push((char, position))

        # Gặp ngoặc đóng.
        elif char in ")]}":

            # Không có ngoặc mở.
            if stack.is_empty():
                return (
                    f"Vị trí {position}: dấu '{char}' không có dấu mở"
                )

            opening, opening_position = stack.peek()

            # Ngoặc đóng không khớp.
            if opening != PAIRS[char]:
                return (
                    f"Vị trí {position}: dấu '{char}' không khớp "
                    f"với '{opening}' ở vị trí {opening_position}"
                )

            # Đúng cặp thì lấy ngoặc mở khỏi stack.
            stack.pop()

    # Kiểm tra nháy kép chưa đóng.
    if in_quote:
        return (
            f"Vị trí {quote_position}: dấu nháy kép chưa được đóng"
        )

    # Kiểm tra ngoặc mở chưa đóng.
    if not stack.is_empty():
        opening, opening_position = stack.peek()

        return (
            f"Vị trí {opening_position}: dấu '{opening}' chưa được đóng"
        )

    return None


def is_balanced(text):
    """True nếu mẫu hợp lệ."""
    return check_template(text) is None


def clean(text):
    """Bỏ khoảng trắng hai đầu và kiểm tra độ dài."""
    text = text.strip()

    if not 1 <= len(text) <= 200:
        raise ValueError(
            "Mẫu in phải có từ 1 đến 200 ký tự"
        )

    return text


def add_template(templates, text):
    """Chỉ thêm mẫu khi dữ liệu và ngoặc hợp lệ."""

    text = clean(text)
    error = check_template(text)

    if error is not None:
        raise ValueError(error)

    templates.append(text)
    return text


def make_templates():
    """Các mẫu đang dùng."""
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}'
    ]
