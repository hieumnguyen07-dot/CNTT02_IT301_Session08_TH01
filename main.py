"""Chương trình menu dòng lệnh hàng chờ bưu cục Viettel Post. Chạy: python main.py"""
from hang_cho import make_line, take_ticket, call_next, position, leave


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - HÀNG CHỜ NHẬN HÀNG =====")
    print("1. Xem hàng chờ")
    print("2. Lấy số")
    print("3. Gọi khách tiếp theo")
    print("4. Tra vị trí")
    print("5. Khách bỏ về")
    print("6. Thoát")


def main():
    line = make_line()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(line.to_text())
            print(f"Đang chờ: {line.count()} khách")

        elif choice == "2":
            ahead = line.count()
            ticket = take_ticket(line)
            print(f"Đã cấp số {ticket}. Phía trước có {ahead} khách.")

        elif choice == "3":
            try:
                ticket = call_next(line)
                print(f"Mời khách số {ticket} đến quầy.")
            except IndexError:
                print("Không còn khách trong hàng chờ.")

        elif choice == "4":
            raw_ticket = input("Số thứ tự: ")
            try:
                pos = position(line, raw_ticket)
                code = raw_ticket.strip().upper()
                print(f"{code} đang ở vị trí {pos}, còn {pos - 1} khách phía trước.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            raw_ticket = input("Số thứ tự: ")
            try:
                code = leave(line, raw_ticket)
                print(f"Khách số {code} đã rời hàng chờ.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "6":
            print("Bưu cục đóng cửa. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
