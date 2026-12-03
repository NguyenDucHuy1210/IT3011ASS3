import re
import timeit


def make_books():
    system_book = [
        ["VP1001", 1200000],
        ["VP1002", 850000],
        ["VP1003", 89000],
        ["VP1005", 760000],
        ["VP1006", 1400000]
    ]

    bank_book = [
        ["VP1002", 850000],
        ["VP1001", 1200000],
        ["VP1003", 98000],
        ["VP1004", 105000],
        ["VP1006", 1400000]
    ]

    return system_book, bank_book


def money(amount):
    return f"{amount:,}đ".replace(",", ".")


def summary(book):
    total = 0

    for transaction in book:
        total += transaction[1]

    return {
        "count": len(book),
        "total": total
    }


def add_tx(book, code, amount):
    if not re.fullmatch(r"VP\d{4}", code):
        return False, "Mã giao dịch không hợp lệ."

    for transaction in book:
        if transaction[0] == code:
            return False, "Mã giao dịch đã tồn tại."

    if not isinstance(amount, int) or amount <= 0:
        return False, "Số tiền phải là số nguyên dương."

    book.append([code, amount])

    return True, "Thêm giao dịch thành công."


def reconcile_v1(system_book, bank_book):
    only_system = []
    only_bank = []
    different_money = []

    for system_tx in system_book:
        found = False

        for bank_tx in bank_book:
            if system_tx[0] == bank_tx[0]:
                found = True

                if system_tx[1] != bank_tx[1]:
                    different_money.append(
                        [
                            system_tx[0],
                            system_tx[1],
                            bank_tx[1]
                        ]
                    )

                break

        if not found:
            only_system.append(system_tx[0])

    for bank_tx in bank_book:
        found = False

        for system_tx in system_book:
            if bank_tx[0] == system_tx[0]:
                found = True
                break

        if not found:
            only_bank.append(bank_tx[0])

    only_system.sort()
    only_bank.sort()
    different_money.sort()

    return only_system, only_bank, different_money


def reconcile_v2(system_book, bank_book):
    system = []

    for transaction in system_book:
        system.append([transaction[0], transaction[1]])

    bank = []

    for transaction in bank_book:
        bank.append([transaction[0], transaction[1]])

    system.sort()
    bank.sort()

    only_system = []
    only_bank = []
    different_money = []

    i = 0
    j = 0

    while i < len(system) and j < len(bank):
        system_code = system[i][0]
        bank_code = bank[j][0]

        if system_code == bank_code:
            if system[i][1] != bank[j][1]:
                different_money.append(
                    [
                        system_code,
                        system[i][1],
                        bank[j][1]
                    ]
                )

            i += 1
            j += 1

        elif system_code < bank_code:
            only_system.append(system_code)
            i += 1

        else:
            only_bank.append(bank_code)
            j += 1

    while i < len(system):
        only_system.append(system[i][0])
        i += 1

    while j < len(bank):
        only_bank.append(bank[j][0])
        j += 1

    return only_system, only_bank, different_money


def make_big_books(n):
    system_book = []
    bank_book = []

    for i in range(n):
        code = f"VP{i + 1:04d}"

        system_book.append([code, 100000 + i])

        if i % 10 == 0:
            bank_book.append([code, 200000 + i])
        else:
            bank_book.append([code, 100000 + i])

    return system_book, bank_book


def benchmark():
    sizes = [1000, 2000, 4000]
    results = []

    previous_v1 = None
    previous_v2 = None

    for n in sizes:
        system_book, bank_book = make_big_books(n)

        time_v1 = timeit.timeit(
            lambda: reconcile_v1(system_book, bank_book),
            number=1
        )

        time_v2 = timeit.timeit(
            lambda: reconcile_v2(system_book, bank_book),
            number=1
        )

        time_v1_ms = time_v1 * 1000
        time_v2_ms = time_v2 * 1000

        ratio_v1 = None
        ratio_v2 = None

        if previous_v1 is not None and previous_v1 != 0:
            ratio_v1 = time_v1_ms / previous_v1

        if previous_v2 is not None and previous_v2 != 0:
            ratio_v2 = time_v2_ms / previous_v2

        results.append(
            {
                "n": n,
                "v1_ms": time_v1_ms,
                "v2_ms": time_v2_ms,
                "v1_ratio": ratio_v1,
                "v2_ratio": ratio_v2
            }
        )

        previous_v1 = time_v1_ms
        previous_v2 = time_v2_ms

    return results