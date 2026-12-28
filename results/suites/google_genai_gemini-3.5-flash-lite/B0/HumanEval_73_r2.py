from solution import smallest_change

def test_smallest_change_example_1():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4

def test_smallest_change_example_2():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1

def test_smallest_change_example_3():
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_smallest_change_already_palindromic_even():
    assert smallest_change([1, 2, 2, 1]) == 0

def test_smallest_change_empty_array():
    assert smallest_change([]) == 0

def test_smallest_change_single_element():
    assert smallest_change([5]) == 0

def test_smallest_change_two_elements_same():
    assert smallest_change([7, 7]) == 0

def test_smallest_change_two_elements_different():
    assert smallest_change([7, 8]) == 1

def test_smallest_change_with_negatives():
    assert smallest_change([-1, 2, -1]) == 0
    assert smallest_change([-1, 2, 3]) == 1

def test_smallest_change_all_different():
    # Length 5: indices compared are (0,4) and (1,3). Middle element (index 2) is ignored.
    assert smallest_change([1, 2, 3, 4, 5]) == 2
