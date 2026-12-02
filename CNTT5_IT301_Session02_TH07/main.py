from doi_soat import make_books, add_tx, reconcile_v1, reconcile_v2, benchmark


def show_summary(he_thong, ngan_hang):
    tong_ht = sum(tx[1] for tx in he_thong)
    tong_ng = sum(tx[1] for tx in ngan_hang)

    print(f"Hệ thống: {len(he_thong)} giao dịch, tổng {tong_ht:,}đ")
    print(f"Ngân hàng: {len(ngan_hang)} giao dịch, tổng {tong_ng:,}đ")


def print_result(result):
    chi_he_thong, chi_ngan_hang, lech = result

    if chi_he_thong:
        print("Chỉ có ở hệ thống: " + ", ".join(chi_he_thong))
    else:
        print("Chỉ có ở hệ thống: (không có)")

    if chi_ngan_hang:
        print("Chỉ có ở ngân hàng: " + ", ".join(chi_ngan_hang))
    else:
        print("Chỉ có ở ngân hàng: (không có)")

    if lech:
        items = []

        for code, amount_ht, amount_ng in lech:
            items.append(
                f"{code} hệ thống {amount_ht:,}đ, ngân hàng {amount_ng:,}đ"
            )

        print("Lệch số tiền: " + "; ".join(items))
    else:
        print("Lệch số tiền: (không có)")


def add_transaction_menu(he_thong, ngan_hang):
    print("1. Thêm vào hệ thống")
    print("2. Thêm vào ngân hàng")

    choice = input("Chọn sổ: ")

    if choice == "1":
        book = he_thong
    elif choice == "2":
        book = ngan_hang
    else:
        print("Lựa chọn không hợp lệ.")
        return

    code = input("Nhập mã giao dịch: ")

    try:
        amount = int(input("Nhập số tiền: "))
    except ValueError:
        print("Số tiền phải là số nguyên dương.")
        return

    try:
        add_tx(book, code, amount)
        print("Đã thêm giao dịch.")
    except ValueError as e:
        print(e)


def reconcile_menu(he_thong, ngan_hang):
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ")

    if choice == "1":
        result = reconcile_v1(he_thong, ngan_hang)
    elif choice == "2":
        result = reconcile_v2(he_thong, ngan_hang)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    print_result(result)


def main():
    he_thong, ngan_hang = make_books()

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
            show_summary(he_thong, ngan_hang)
        elif choice == "2":
            add_transaction_menu(he_thong, ngan_hang)
        elif choice == "3":
            reconcile_menu(he_thong, ngan_hang)
        elif choice == "4":
            benchmark()
        elif choice == "5":
            print("Đã lưu biên bản đối soát. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()