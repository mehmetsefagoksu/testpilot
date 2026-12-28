from solution import exchange

def test_example_1():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_example_2():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_all_even_lst1():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_odd_count_equals_even_count():
    assert exchange([1, 3], [2, 4]) == "YES"

def test_odd_count_greater_than_even_count():
    assert exchange([1, 3, 5], [2, 4]) == "NO"

def test_even_count_greater_than_odd_count():
    assert exchange([1], [2, 4, 6]) == "YES"
