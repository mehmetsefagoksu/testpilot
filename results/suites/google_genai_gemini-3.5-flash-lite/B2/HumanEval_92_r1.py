from solution import any_int

def test_examples():
    assert any_int(5, 2, 7) is True
    assert any_int(3, 2, 2) is False
    assert any_int(3, -2, 1) is True
    assert any_int(3.6, -2.2, 2) is False

def test_permutations_sum():
    # x + y == z
    assert any_int(2, 3, 5) is True
    # x + z == y
    assert any_int(2, 5, 3) is True
    # y + z == x
    assert any_int(7, 5, 2) is True

def test_no_sum_match():
    assert any_int(1, 1, 1) is False

def test_non_integers():
    assert any_int(3.0, 2, 5) is False
    assert any_int(3, 2.0, 5) is False
    assert any_int(3, 2, 5.0) is False
    assert any_int("5", 2, 7) is False
    assert any_int(5, "2", 7) is False
    assert any_int(5, 2, "7") is False

def test_outer_if_false():
    # Covers outer isinstance returning False
    assert any_int(3.6, -2.2, 2) is False
