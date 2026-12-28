from solution import any_int


def test_docstring_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False


def test_each_position_is_the_sum():
    # z = x + y
    assert any_int(5, 2, 7) is True
    # y = x + z
    assert any_int(2, 7, 5) is True
    # x = y + z
    assert any_int(7, 5, 2) is True


def test_zero_cases():
    assert any_int(0, 0, 0) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 0, 5) is True
    assert any_int(5, 5, 0) is True
    assert any_int(0, 0, 1) is False
    assert any_int(0, 5, 6) is False


def test_negative_numbers():
    assert any_int(-1, -2, -3) is True
    assert any_int(3, -2, 1) is True
    assert any_int(-5, -2, -7) is True
    assert any_int(-1, -2, 3) is True
    assert any_int(-1, -2, -4) is False
    assert any_int(-5, 2, 3) is True


def test_non_integers_rejected():
    assert any_int(1.0, 2, 3) is False
    assert any_int(1, 2.0, 3) is False
    assert any_int(1, 2, 3.0) is False
    assert any_int(1.5, 1.5, 3) is False
    assert any_int(-1.5, 2.5, 1) is False


def test_non_numeric_types_rejected():
    assert any_int("1", 2, 3) is False
    assert any_int(1, "2", 3) is False
    assert any_int(1, 2, "3") is False
    assert any_int(None, 2, 3) is False
    assert any_int(1, None, 3) is False
    assert any_int(True, True, 2) is False  # bool is subclass of int; 1+1==2 would hold
    assert any_int(1, 2, 3) is True


def test_all_integers_but_no_sum_relation():
    assert any_int(1, 2, 4) is False
    assert any_int(3, 2, 2) is False
    assert any_int(10, 20, 30.5) is False
    assert any_int(10, 20, 25) is False
    assert any_int(1, 1, 1) is False


def test_repeated_arguments():
    assert any_int(2, 2, 4) is True
    assert any_int(4, 2, 2) is True
    assert any_int(2, 4, 2) is True
    assert any_int(2, 2, 2) is False


def test_large_values():
    assert any_int(10**9, 10**9, 2 * 10**9) is True
    assert any_int(10**9, 10**9, 2 * 10**9 + 1) is False


def test_return_types():
    results = [any_int(5, 2, 7), any_int(3, 2, 2), any_int(1.0, 2, 3)]
    assert all(isinstance(r, bool) for r in results)
