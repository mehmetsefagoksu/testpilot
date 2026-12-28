from solution import any_int

def test_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False

def test_permutations_and_sums():
    # x + y == z
    assert any_int(1, 2, 3) is True
    # x + z == y
    assert any_int(1, 3, 2) is True
    # y + z == x
    assert any_int(3, 1, 2) is True

def test_no_sum_matches():
    assert any_int(1, 1, 1) is False
    assert any_int(0, 0, 0) is True

def test_non_integers():
    assert any_int(1.0, 2, 3) is False
    assert any_int(1, 2.0, 3) is False
    assert any_int(1, 2, 3.0) is False
    assert any_int(1, 2, "3") is False
    assert any_int(None, 2, 3) is False

def test_bool_inputs():
    # In Python, bool is a subclass of int, so isinstance(True, int) is True.
    # Therefore any_int(True, 2, 3) evaluates True + 2 == 3 -> True.
    assert any_int(True, 2, 3) is True
