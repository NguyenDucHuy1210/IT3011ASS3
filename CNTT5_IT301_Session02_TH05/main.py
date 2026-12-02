from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark


def print_menu():
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def show_latest(logs):
    text = input("Số lượt cần xem: ").strip()

    try:
        k = int(text)
        if k <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return

    for i, log in enumerate(latest(logs, k), 1):
        print(f"{i}. {to_text(log[1])} | {log[0]}")


def add_new_swipe(logs):
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")

    try:
        log = add_swipe(logs, card, time_text)
        print(f"Đã ghi lượt {log[0]} lúc {to_text(log[1])}. Tổng {len(logs)} lượt.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def lookup(logs):
    while True:
        print("1. Số lượt của một thẻ  2. Giờ đông nhất")
        choice = input("Chọn tra cứu: ").strip()

        if choice == "1":
            card = input("Mã thẻ: ")
            print(f"Thẻ {card.strip().upper()} quẹt {count_card(logs, card)} lượt.")
            return

        if choice == "2":
            hour, count = busiest_hour(logs)

            if hour is None:
                print("Giờ đông nhất: Không có lượt quẹt.")
            else:
                print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {count} lượt.")
            return

        print("Lựa chọn không hợp lệ.")


def show_benchmark():
    rows = benchmark((20000, 40000, 80000), number=10)

    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")

    previous_count = None
    previous_busiest = None

    for n, count_ms, busiest_ms in rows:
        line = f"{n} | {count_ms:.3f} | {busiest_ms:.3f}"

        if previous_count is not None:
            count_ratio = count_ms / previous_count
            busiest_ratio = busiest_ms / previous_busiest
            line += f" | ratio {count_ratio:.2f}x | {busiest_ratio:.2f}x"

        print(line)

        previous_count = count_ms
        previous_busiest = busiest_ms


def main():
    logs = make_logs()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_latest(logs)
        elif choice == "2":
            add_new_swipe(logs)
        elif choice == "3":
            lookup(logs)
        elif choice == "4":
            show_benchmark()
        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
