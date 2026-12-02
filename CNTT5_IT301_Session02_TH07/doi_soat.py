import re
import timeit


def make_books():
    he_thong = [
        ["VP1001", 1250000],
        ["VP1002", 750000],
        ["VP1003", 89000],
        ["VP1005", 320000],
        ["VP1006", 2890000],
    ]

    ngan_hang = [
        ["VP1006", 2890000],
        ["VP1004", 420000],
        ["VP1003", 98000],
        ["VP1001", 1250000],
        ["VP1002", 750000],
    ]

    return [tx[:] for tx in he_thong], [tx[:] for tx in ngan_hang]


def make_big_books(n):
    if n < 0:
        raise ValueError("n phải không âm")

    he_thong = []
    ngan_hang = []

    for i in range(1, n + 1):
        he_thong.append([f"VP{i:04d}", i * 1000])
        ngan_hang.append([f"VP{i:04d}", i * 1000])

    return he_thong, ngan_hang


def _result_sort(chi_he_thong, chi_ngan_hang, lech):
    chi_he_thong.sort()
    chi_ngan_hang.sort()
    lech.sort()

    return chi_he_thong, chi_ngan_hang, lech


def reconcile_v1(he_thong, ngan_hang):
    chi_he_thong = []
    chi_ngan_hang = []
    lech = []

    for tx_ht in he_thong:
        found = False

        for tx_ng in ngan_hang:
            if tx_ht[0] == tx_ng[0]:
                found = True

                if tx_ht[1] != tx_ng[1]:
                    lech.append([tx_ht[0], tx_ht[1], tx_ng[1]])

                break

        if not found:
            chi_he_thong.append(tx_ht[0])

    for tx_ng in ngan_hang:
        found = False

        for tx_ht in he_thong:
            if tx_ng[0] == tx_ht[0]:
                found = True
                break

        if not found:
            chi_ngan_hang.append(tx_ng[0])

    return _result_sort(chi_he_thong, chi_ngan_hang, lech)


def reconcile_v2(he_thong, ngan_hang):
    he_thong_map = {}
    ngan_hang_map = {}

    for code, amount in he_thong:
        he_thong_map[code] = amount

    for code, amount in ngan_hang:
        ngan_hang_map[code] = amount

    chi_he_thong = []
    chi_ngan_hang = []
    lech = []

    for code in he_thong_map:
        if code not in ngan_hang_map:
            if code not in ngan_hang_map:
                chi_he_thong.append(code)
        elif he_thong_map[code] != ngan_hang_map[code]:
            lech.append([
                code,
                he_thong_map[code],
                ngan_hang_map[code]
            ])

    for code in ngan_hang_map:
        if code not in he_thong_map:
            chi_ngan_hang.append(code)

    return _result_sort(chi_he_thong, chi_ngan_hang, lech)


def add_tx(book, code, amount):
    """Thêm giao dịch vào sổ.

    Mã phải có dạng VP + đúng 4 chữ số.
    Mã không được trùng trong sổ.
    Số tiền phải là số nguyên dương.

    Raises:
        ValueError: nếu mã hoặc số tiền không hợp lệ, hoặc mã đã tồn tại.
    """
    if not re.fullmatch(r"VP\d{4}", code):
        raise ValueError("Mã giao dịch phải có dạng VP + 4 chữ số.")

    for tx in book:
        if tx[0] == code:
            raise ValueError("Mã giao dịch đã tồn tại trong sổ.")

    if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương.")

    book.append([code, amount])


def benchmark():
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

    previous_v1 = None
    previous_v2 = None

    for n in [1000, 2000, 4000]:
        setup = f"he_thong, ngan_hang = make_big_books({n})"

        t1 = timeit.timeit(
            "reconcile_v1(he_thong, ngan_hang)",
            setup=setup,
            globals={
                "make_big_books": make_big_books,
                "reconcile_v1": reconcile_v1,
            },
            number=1,
        )

        t2 = timeit.timeit(
            "reconcile_v2(he_thong, ngan_hang)",
            setup=setup,
            globals={
                "make_big_books": make_big_books,
                "reconcile_v2": reconcile_v2,
            },
            number=1,
        )

        ms1 = t1 * 1000
        ms2 = t2 * 1000

        extra1 = ""
        extra2 = ""

        if previous_v1 is not None:
            extra1 = f" (x{ms1 / previous_v1:.1f})"
            extra2 = f" (x{ms2 / previous_v2:.1f})"

        print(f"{n} | {ms1:.1f}{extra1} | {ms2:.1f}{extra2}")

        previous_v1 = ms1
        previous_v2 = ms2