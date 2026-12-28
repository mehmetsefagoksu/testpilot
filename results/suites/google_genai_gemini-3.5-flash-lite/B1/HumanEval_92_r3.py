from solution import any_int

def test_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False

def test_permutations_and_negative_sums():
    assert any_int(7, 5, 2) is True
    assert any_int(2, 7, 5) is True
    assert any_int(-3, -2, -5) is True
    assert any_int(-5, -2, -3) is True

def test_non_integers():
    assert any_int(5.0, 2, 7) is False
    assert any_int(5, 2.0, 7) is False
    assert any_int(5, 2, 7.0) is False
    assert any_int("5", 2, 7) is False
    assert any_int(True, False, True) is True  # True is an instance of int in Python!
    assert any_int(False, False, False) is True

def test_zero_and_edge_cases():
    assert any_int(0, 0, 0) is True
    assert any_int(0, 5, 5) is True
    assert any_int(5, 0, 5) is True
    assert any_int(5, 5, 0) is True
    assert any_int(1, 1, 3) is False
