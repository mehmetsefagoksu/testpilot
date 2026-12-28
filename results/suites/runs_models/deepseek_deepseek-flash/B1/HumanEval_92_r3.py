from solution import any_int


def test_docstring_example_true():
    assert any_int(5, 2, 7) is True


def test_docstring_example_false():
    assert any_int(3, 2, 2) is False


def test_docstring_example_negative():
    assert any_int(3, -2, 1) is True


def test_docstring_example_floats():
    assert any_int(3.6, -2.2, 2) is False


def test_each_position_as_sum():
    assert any_int(7, 5, 2) is True
    assert any_int(2, 7, 5) is True
    assert any_int(5, 2, 7) is True


def test_zero_cases():
    assert any_int(0, 0, 0) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 0, 5) is True
    assert any_int(0, 1, 2) is False


def test_negative_cases():
    assert any_int(-5, -2, -7) is True
    assert any_int(-1, -2, 3) is False
    assert any_int(-3, 5, 2) is True
    assert any_int(2, -5, -3) is True


def test_all_positive_non_satisfying():
    assert any_int(1, 2, 4) is False
    assert any_int(10, 10, 10) is False


def test_float_arguments_return_false():
    assert any_int(2.0, 3.0, 5.0) is False
    assert any_int(2, 3, 5.0) is False
    assert any_int(2.0, 3, 5) is False
    assert any_int(2, 3.0, 5) is False
    assert any_int(1.5, 0.5, 2) is False


def test_bool_arguments_are_ints():
    # True == 1 and False == 0, and bool is a subclass of int
    assert any_int(True, True, 2) is True
    assert any_int(False, 5, 5) is True
    assert any_int(True, 1, 2) is True


def test_non_numeric_types_return_false():
    assert any_int("1", 2, 3) is False
    assert any_int(None, 2, 3) is False
    assert any_int([1], 2, 3) is False


def test_results_are_plain_bools():
    assert isinstance(any_int(5, 2, 7), bool)
    assert isinstance(any_int(1, 2, 4), bool)
    assert isinstance(any_int(2.0, 3.0, 5.0), bool)
