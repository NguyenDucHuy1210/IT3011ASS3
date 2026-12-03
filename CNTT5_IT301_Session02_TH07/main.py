from doi_soat import (
    make_books,
    money,
    summary,
    add_tx,
    reconcile_v1,
    reconcile_v2,
    benchmark
)


def print_summary(system_book, bank_book):
    system_summary = summary(system_book)
    bank_summary = summary(bank_book)

    print(
        f"Hệ thống: {system_summary['count']} giao dịch, "
        f"tổng {money(system_summary['total'])}"
    )

    print(
        f"Ngân hàng: {bank_summary['count']} giao dịch, "
        f"tổng {money(bank_summary['total'])}"
    )


def print_reconcile_result(result):
    only_system, only_bank, different_money = result

    if len(only_system) == 0:
        print("Chỉ có ở hệ thống: (không có)")
    else:
        print(
            "Chỉ có ở hệ thống: "
            + ", ".join(only_system)
        )

    if len(only_bank) == 0:
        print("Chỉ có ở ngân hàng: (không có)")
    else:
        print(
            "Chỉ có ở ngân hàng: "
            + ", ".join(only_bank)
        )

    if len(different_money) == 0:
        print("Lệch số tiền: (không có)")
    else:
        text = []

        for transaction in different_money:
            text.append(
                f"{transaction[0]} "
                f"hệ thống {money(transaction[1])}, "
                f"ngân hàng {money(transaction[2])}"
            )

        print("Lệch số tiền: " + "; ".join(text))


def add_transaction_menu(system_book, bank_book):
    print()
    print("1. Thêm vào sổ hệ thống")
    print("2. Thêm vào sổ ngân hàng")

    choice = input("Chọn sổ (1-2): ")

    if choice == "1":
        book = system_book
    elif choice == "2":
        book = bank_book
    else:
        print("Lựa chọn không hợp lệ.")
        return

    code = input("Nhập mã giao dịch: ")

    amount_text = input("Nhập số tiền: ")

    try:
        amount = int(amount_text)
    except ValueError:
        print("Số tiền phải là số nguyên dương.")
        return

    success, message = add_tx(book, code, amount)

    print(message)


def reconcile_menu(system_book, bank_book):
    print()
    print("1. Giải pháp 1")
    print("2. Giải pháp 2")

    choice = input("Chọn giải pháp: ")

    if choice == "1":
        result = reconcile_v1(system_book, bank_book)
    elif choice == "2":
        result = reconcile_v2(system_book, bank_book)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    print_reconcile_result(result)


def benchmark_menu():
    results = benchmark()

    print()
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

    for result in results:
        v1_text = f"{result['v1_ms']:.2f}"
        v2_text = f"{result['v2_ms']:.2f}"

        if result["v1_ratio"] is not None:
            v1_text += f" (x{result['v1_ratio']:.2f})"

        if result["v2_ratio"] is not None:
            v2_text += f" (x{result['v2_ratio']:.2f})"

        print(
            f"{result['n']} | {v1_text} | {v2_text}"
        )


def main():
    system_book, bank_book = make_books()

    while True:
        print()
        print("===== VNPAY - ĐỐI SOÁT CUỐI NGÀY =====")
        print("1. Xem tóm tắt hai sổ")
        print("2. Thêm giao dịch")
        print("3. Đối soát")
        print("4. Đo so sánh hai giải pháp")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            print_summary(system_book, bank_book)

        elif choice == "2":
            add_transaction_menu(system_book, bank_book)

        elif choice == "3":
            reconcile_menu(system_book, bank_book)

        elif choice == "4":
            benchmark_menu()

        elif choice == "5":
            print("Đã lưu biên bản đối soát. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()