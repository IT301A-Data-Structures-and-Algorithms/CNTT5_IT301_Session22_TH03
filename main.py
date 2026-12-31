"""Chương trình menu dòng lệnh xem khung giờ đông chuyến của Be. Chạy: python main.py"""
from chuyen_theo_gio import make_trips, check_window, busiest, quietest, moving_average


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====")
    print("1. Xem số chuyến từng giờ")
    print("2. Khung giờ đông nhất")
    print("3. Khung giờ vắng nhất")
    print("4. Trung bình trượt")
    print("5. Thoát")


def span(start, k):
    """Có sẵn. Khung bắt đầu ở giờ start, dài k giờ -> "17h-19h" (giờ đầu và giờ cuối của khung)."""
    return "%dh-%dh" % (start, start + k - 1)


def show_trips(trips):
    """Chức năng 1: in số chuyến từng giờ và số giờ."""
    for hour, count in enumerate(trips):
        print(f"{hour}h: {count} chuyến")
    print(f"Có {len(trips)} giờ")


def ask_window(hours):
    """Hỏi số giờ của khung; trả int từ 1 đến hours, sai thì báo ValueError."""
    text = input("Số giờ của khung: ")
    try:
        return check_window(text, hours)
    except ValueError:
        # Ký tự như "²" qua được isdigit() nhưng int() báo lỗi tiếng Anh: luôn đổi về thông báo của đề
        raise ValueError(f"Số giờ phải là số nguyên từ 1 đến {hours}") from None


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    trips = make_trips()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_trips(trips)
            elif choice == "2":
                k = ask_window(len(trips))
                start, total = busiest(trips, k)
                print(f"Đông nhất: {span(start, k)}, {total} chuyến")
            elif choice == "3":
                k = ask_window(len(trips))
                start, total = quietest(trips, k)
                print(f"Vắng nhất: {span(start, k)}, {total} chuyến")
            elif choice == "4":
                k = ask_window(len(trips))
                averages = moving_average(trips, k)
                values = " ".join(f"{average:.1f}" for average in averages)
                print(f"Trung bình trượt {k} giờ ({len(averages)} khung): {values}")
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            # Số giờ sai: báo lỗi rồi quay lại menu
            print(f"Lỗi: {error}")
        except EOFError:
            # Hết dữ liệu nhập (ví dụ chạy bằng tệp): thoát êm
            print()
            print("Tạm biệt!")
            break


if __name__ == "__main__":
    main()
