from solution import exchange

def test_example_1():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_example_2():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_all_even_lst1():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_odd_greater_than_even():
    assert exchange([1, 3, 5], [2, 4]) == "NO"

def test_even_equals_odd():
    assert exchange([1, 3], [2, 4]) == "YES"

def test_even_greater_than_odd():
    assert exchange([1], [2, 4, 6]) == "YES"

def test_negative_numbers():
    assert exchange([-1, -2, -3], [-2, -4]) == "YES"
    assert exchange([-1], [-1, -3]) == "NO"

def test_zero_handling():
    assert exchange([1], [0]) == "YES"
    assert exchange([1, 3], [1]) == "NO"
