from doi_soat import (
    make_books,
    make_big_books,
    add_tx,
    reconcile_v1,
    reconcile_v2,
)


def test_same_result():
    he_thong, ngan_hang = make_books()

    assert reconcile_v1(he_thong, ngan_hang) == reconcile_v2(
        he_thong, ngan_hang
    )


def test_sample_result():
    he_thong, ngan_hang = make_books()

    result = reconcile_v2(he_thong, ngan_hang)

    assert result == (
        ["VP1005"],
        ["VP1004"],
        [["VP1003", 89000, 98000]],
    )


def test_empty_books():
    result = reconcile_v2([], [["VP1001", 10000], ["VP1002", 20000]])

    assert result == (
        [],
        ["VP1001", "VP1002"],
        [],
    )

    result = reconcile_v2([["VP1003", 30000]], [])

    assert result == (
        ["VP1003"],
        [],
        [],
    )


def test_different_order():
    he_thong = [
        ["VP1003", 30000],
        ["VP1001", 10000],
        ["VP1002", 20000],
    ]

    ngan_hang = [
        ["VP1002", 20000],
        ["VP1003", 30000],
        ["VP1001", 10000],
    ]

    assert reconcile_v1(he_thong, ngan_hang) == ([], [], [])
    assert reconcile_v2(he_thong, ngan_hang) == ([], [], [])


def test_not_change_books():
    he_thong, ngan_hang = make_books()

    he_thong_before = [tx[:] for tx in he_thong]
    ngan_hang_before = [tx[:] for tx in ngan_hang]

    reconcile_v1(he_thong, ngan_hang)
    reconcile_v2(he_thong, ngan_hang)

    assert he_thong == he_thong_before
    assert ngan_hang == ngan_hang_before


def test_add_tx():
    book = []

    add_tx(book, "VP1234", 50000)

    assert book == [["VP1234", 50000]]


def test_add_tx_invalid_code():
    book = []

    try:
        add_tx(book, "ABC1234", 50000)
        assert False
    except ValueError as e:
        assert str(e) == "Mã giao dịch phải có dạng VP + 4 chữ số."


def test_add_tx_duplicate():
    book = [["VP1234", 50000]]
    try:
        add_tx(book, "VP1234", 70000)
        assert False
    except ValueError as e:
        assert str(e) == "Mã giao dịch đã tồn tại trong sổ."


def test_add_tx_invalid_amount():
    book = []

    for amount in [0, -100, "50000"]:
        try:
            add_tx(book, "VP1234", amount)
            assert False
        except ValueError as e:
            assert str(e) == "Số tiền phải là số nguyên dương."


def test_big_books():
    he_thong, ngan_hang = make_big_books(1000)

    assert len(he_thong) == 1000
    assert len(ngan_hang) == 1000
    assert he_thong[0] == ["VP0001", 1000]
    assert he_thong[-1] == ["VP1000", 1000000]


def run_all_tests():
    tests = [
        test_same_result,
        test_sample_result,
        test_empty_books,
        test_different_order,
        test_not_change_books,
        test_add_tx,
        test_add_tx_invalid_code,
        test_add_tx_duplicate,
        test_add_tx_invalid_amount,
        test_big_books,
    ]

    for test in tests:
        test()

    print(f"Đã kiểm tra {len(tests)} test: PASS")


if __name__ == "__main__":
    run_all_tests()
