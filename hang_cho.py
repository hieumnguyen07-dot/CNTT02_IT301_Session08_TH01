"""Nghiệp vụ hàng chờ nhận hàng tại bưu cục Viettel Post.

Hàng chờ là danh sách liên kết đơn có head (khách được gọi tiếp theo) và tail (khách vừa lấy số).
Mỗi node giữ một số thứ tự dạng "VP001". Không dùng list Python để lưu hàng chờ.
"""

EMPTY_MESSAGE = "danh sách rỗng, không có phần tử để lấy"


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class WaitingLine:
    """Danh sách liên kết đơn có head, tail; issued là số lượt đã cấp số."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.issued = 0

    def to_text(self):
        """Có sẵn. Chuỗi dạng "VP001 -> VP002 -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_last(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def remove_first(self):
        if self.head is None:
            raise IndexError(EMPTY_MESSAGE)

        removed_value = self.head.value
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        return removed_value

    def count(self):
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def find(self, value):
        index = 0
        current = self.head
        while current is not None:
            if current.value == value:
                return index
            current = current.next
            index += 1
        return None

    def remove(self, value):
        previous = None
        current = self.head

        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                    if self.head is None:
                        self.tail = None
                else:
                    previous.next = current.next
                    if current is self.tail:
                        self.tail = previous
                return True

            previous = current
            current = current.next

        return False


def take_ticket(line):
    line.issued += 1
    ticket = f"VP{line.issued:03d}"
    line.add_last(ticket)
    return ticket


def make_line():
    line = WaitingLine()
    for _ in range(4):
        take_ticket(line)
    return line


def normalize(text):
    if not isinstance(text, str):
        raise ValueError("Số thứ tự phải có dạng VP và 3 chữ số")

    cleaned = text.strip().upper()
    if len(cleaned) != 5 or not cleaned.startswith("VP") or not cleaned[2:].isdigit():
        raise ValueError("Số thứ tự phải có dạng VP và 3 chữ số")

    return cleaned


def call_next(line):
    return line.remove_first()


def position(line, text):
    code = normalize(text)
    index = line.find(code)
    if index is None:
        raise ValueError(f"Không có số {code} trong hàng chờ")
    return index + 1


def leave(line, text):
    code = normalize(text)
    if not line.remove(code):
        raise ValueError(f"Không có số {code} trong hàng chờ")
    return code
