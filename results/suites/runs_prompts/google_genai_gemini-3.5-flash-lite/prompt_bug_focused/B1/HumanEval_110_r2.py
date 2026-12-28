from solution import exchange

def test_example_1():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_example_2():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_already_all_even_lst1():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_even_ge_odd_exact():
    # lst1 has 2 odds ([1, 3]), lst2 has 2 evens ([2, 4]) -> even (2) >= odd (2) => YES
    assert exchange([1, 3], [2, 4]) == "YES"

def test_even_gt_odd():
    # lst1 has 1 odd ([1]), lst2 has 3 evens ([2, 4, 6]) -> even (3) >= odd (1) => YES
    assert exchange([1], [2, 4, 6]) == "YES"

def test_even_lt_odd_by_one():
    # lst1 has 3 odds ([1, 3, 5]), lst2 has 2 evens ([2, 4, 1]) -> even (2) < odd (3) => NO
    assert exchange([1, 3, 5], [2, 4, 1]) == "NO"

def test_single_element_lists():
    assert exchange([1], [2]) == "YES"
    assert exchange([1], [1]) == "NO"
    assert exchange([2], [1]) == "YES"
    assert exchange([2], [2]) == "YES"

def test_negative_numbers():
    # In Python, negative odd numbers modulo 2 give 1 (`-1 % 2 == 1`, `-3 % 2 == 1`).
    # In lst1: -1 and -3 are odd (count = 2).
    # In lst2: -2 and -4 are even (count = 2).
    # even (2) >= odd (2) => YES
    assert exchange([-1, -3], [-2, -4]) == "YES"
    assert exchange([-1, -3, -5], [-2]) == "NO"
