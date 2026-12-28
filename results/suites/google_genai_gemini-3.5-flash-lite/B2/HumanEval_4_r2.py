from solution import mean_absolute_deviation

def test_docstring_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0

def test_zeros():
    assert mean_absolute_deviation([0.0, 0.0, 0.0]) == 0.0

def test_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0
