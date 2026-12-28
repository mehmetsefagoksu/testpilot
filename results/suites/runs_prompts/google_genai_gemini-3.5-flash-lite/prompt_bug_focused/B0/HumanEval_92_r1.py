from solution import any_int

def test_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False

def test_permutations_of_sum():
    # x + y == z
    assert any_int(1, 2, 3) is True
    # x + z == y
    assert any_int(1, 3, 2) is True
    # y + z == x
    assert any_int(3, 1, 2) is True

def test_non_integers():
    # Floats that look like integers or are actual floats
    assert any_int(5.0, 2, 7) is False
    assert any_int(5, 2.0, 7) is False
    assert any_int(5, 2, 7.0) is False
    assert any_int(1.0, 2.0, 3.0) is False

    # Booleans (in Python, bool is a subclass of int, but standard type checking with isinstance might be tricky depending on implementation. Here the code uses isinstance(..., int), which in Python evaluates True for bool. Let's check how it behaves or just test non-int types like strings/None).
    assert any_int("5", 2, 7) is False
    assert any_int(5, "2", 7) is False
    assert any_int(5, 2, "7") is False
    assert any_int(None, 2, 7) is False

def test_negative_integers():
    assert any_int(-5, -2, -7) is True
    assert any_int(-3, 2, -1) is True
    assert any_int(-3, -2, -5) is True

def test_zeros():
    assert any_int(0, 0, 0) is True
    assert any_int(5, 0, 5) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 5, 0) is True
    assert any_int(0, 0, 1) is False

def test_false_cases_sum_mismatch():
    assert any_int(1, 1, 1) is False
    assert any_int(10, 2, 3) is False
