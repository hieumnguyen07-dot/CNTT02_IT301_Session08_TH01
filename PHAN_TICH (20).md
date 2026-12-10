# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| **1. Xem hàng chờ** | Chọn 1 (str) | <chuỗi to_text()> và Đang chờ: <n> khách | Hàng trống: None và Đang chờ: 0 khách |
| **2. Lấy số** | Chọn 2 (str) | Đã cấp số <VPxxx>. Phía trước có <k> khách. | Hàng cũ đã gọi hết hoặc bỏ về hết: <k> vẫn tính chính xác theo số node hiện có trước khi thêm; issued tăng liên tục không dùng lại số cũ |
| **3. Gọi khách tiếp theo** | Chọn 3 (str) | Mời khách số <VPxxx> đến quầy. | Hàng trống (remove_first báo IndexError("danh sách rỗng, không có phần tử để lấy")): Không còn khách trong hàng chờ. |
| **4. Tra vị trí** | Chọn 4 (str), sau đó nhập số thứ tự (str, ví dụ vp003 hoặc VP003) | <VPxxx> đang ở vị trí <p>, còn <p-1> khách phía trước. | Sai định dạng: Lỗi: Số thứ tự phải có dạng VP và 3 chữ số; Không có trong hàng: Lỗi: Không có số <VPxxx> trong hàng chờ |
| **5. Khách bỏ về** | Chọn 5 (str), sau đó nhập số thứ tự (str) | Khách số <VPxxx> đã rời hàng chờ. | Sai định dạng: Lỗi: Số thứ tự phải có dạng VP và 3 chữ số; Không có trong hàng: Lỗi: Không có số <VPxxx> trong hàng chờ; Xóa trúng tail: tail lùi về node trước đó |
| **6. Thoát** | Chọn 6 (str) | Bưu cục đóng cửa. Hẹn gặp lại! | Nhập lựa chọn menu sai (vd: x, 0, 7, rỗng): Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. |

## 2. Luồng chương trình

1. Khởi tạo line = make_line() (đã có VP001 -> VP002 -> VP003 -> VP004 -> None, issued = 4).
2. Vào vòng lặp menu:
   * Gọi show_menu() để in menu chính.
   * Đọc lựa chọn choice = input("Chọn chức năng (1-6): ").strip().
   * **Nếu choice == "1"**: in line.to_text() và f"Đang chờ: {line.count()} khách".
   * **Nếu choice == "2"**: ghi nhận ahead = line.count(), gọi ticket = take_ticket(line), in f"Đã cấp số {ticket}. Phía trước có {ahead} khách.".
   * **Nếu choice == "3"**: gọi call_next(line) trong khối try ... except IndexError; nếu thành công in f"Mời khách số {ticket} đến quầy.", nếu rỗng in "Không còn khách trong hàng chờ.".
   * **Nếu choice == "4"**: đọc raw = input("Số thứ tự: "), gọi pos = position(line, raw) và code = normalize(raw) trong khối try ... except ValueError; in f"{code} đang ở vị trí {pos}, còn {pos - 1} khách phía trước." hoặc f"Lỗi: {err}".
   * **Nếu choice == "5"**: đọc raw = input("Số thứ tự: "), gọi code = leave(line, raw) trong khối try ... except ValueError; in f"Khách số {code} đã rời hàng chờ." hoặc f"Lỗi: {err}".
   * **Nếu choice == "6"**: in "Bưu cục đóng cửa. Hẹn gặp lại!" và break thoát vòng lặp.
   * **Trường hợp khác**: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6." và quay lại đầu vòng lặp.

## 3. Sơ đồ head, tail sau từng thao tác

### Trạng thái ban đầu (make_line(), issued = 4)

```
head                                            tail
  │                                               │
  ▼                                               ▼
[VP001] ──▶ [VP002] ──▶ [VP003] ──▶ [VP004] ──▶ None
```

### Sau thao tác 3: Gọi khách tiếp theo (call_next -> lấy VP001, issued = 4)

```
head                            tail
  │                               │
  ▼                               ▼
[VP002] ──▶ [VP003] ──▶ [VP004] ──▶ None
```

### Sau thao tác 2: Lấy số (take_ticket -> cấp VP005, issued = 5)

```
head                                            tail
  │                                               │
  ▼                                               ▼
[VP002] ──▶ [VP003] ──▶ [VP004] ──▶ [VP005] ──▶ None
```

### Sau thao tác 5: Khách cuối bỏ về (leave("VP005") -> xóa tail, tail lùi về VP004, issued = 5)

```
head                            tail
  │                               │
  ▼                               ▼
[VP002] ──▶ [VP003] ──▶ [VP004] ──▶ None
```

### Sau thao tác 2 tiếp theo: Lấy số mới (take_ticket -> cấp VP006, issued = 6)

```
head                                            tail
  │                                               │
  ▼                                               ▼
[VP002] ──▶ [VP003] ──▶ [VP004] ──▶ [VP006] ──▶ None
```

### Khi gọi hết khách đến rỗng (head = None, tail = None)

```
head -> None
tail -> None
```

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
| --- | --- | --- | --- |
| remove_first | Rỗng | head = None, tail = None | Báo IndexError("danh sách rỗng, không có phần tử để lấy"); head và tail vẫn None |
| remove_first | Một node | head = tail -> \[A\] -> None | Trả về "A"; head = None, tail = None |
| remove_first | Nhiều node | head -> \[A\] -> \[B\] -> None, tail -> \[B\] | Trả về "A"; head -> \[B\] -> None, tail -> \[B\] |
| remove | Rỗng | head = None, tail = None | Trả về False; head = None, tail = None |
| remove | Một node (trúng) | head = tail -> \[A\] -> None, xóa "A" | Trả về True; head = None, tail = None |
| remove | Trúng head (nhiều node) | head -> \[A\] -> \[B\] -> None, tail -> \[B\], xóa "A" | Trả về True; head -> \[B\] -> None, tail -> \[B\] |
| remove | Trúng tail (nhiều node) | head -> \[B\] -> \[C\] -> None, tail -> \[C\], xóa "C" | Trả về True; head -> \[B\] -> None, tail -> \[B\] |
| remove | Không có trong danh sách | head -> \[B\] -> \[C\] -> None, tail -> \[C\], xóa "X" | Trả về False; danh sách và head, tail giữ nguyên |

## 5. Big-O

| Phương thức | Big-O (Thời gian) | Lý do |
| --- | --- | --- |
| add_last | $O(1)$ | Nối trực tiếp vào self.tail.next và cập nhật self.tail (hoặc gán cả head, tail nếu rỗng) |
| remove_first | $O(1)$ | Đọc self.head.value và dời self.head = self.head.next ngay lập tức; đưa tail = None nếu rỗng |
| count | $O(n)$ | Phải duyệt tuần tự từ self.head đến hết danh sách ($n$ node) |
| find | $O(n)$ | Trường hợp xấu nhất duyệt hết $n$ node để tìm giá trị hoặc kết luận không có |
| remove | $O(n)$ | Danh sách liên kết đơn không có con trỏ prev, cần duyệt từ head để tìm node và cập nhật tail nếu xóa node cuối |
