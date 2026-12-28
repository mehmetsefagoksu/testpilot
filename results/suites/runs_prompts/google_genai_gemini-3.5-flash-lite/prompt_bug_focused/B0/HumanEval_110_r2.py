from solution import exchange

def test_exchange_example_yes():
    # Example from docstring where it's possible
    # lst1 has 2 odds ([1, 3]), lst2 has 2 evens ([2, 4]) -> even (2) >= odd (2) -> "YES"
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_exchange_example_no():
    # Example from docstring where it's not possible
    # lst1 has 2 odds ([1, 3]), lst2 has 1 even ([4] and [1, 5, 3] are odd) -> even (1) < odd (2) -> "NO"
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_exchange_all_already_even():
    # lst1 already has all even numbers (odd = 0)
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_exchange_all_odd_lst1_enough_even_lst2():
    # lst1 has all odd numbers, lst2 has enough even numbers
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"

def test_exchange_all_odd_lst1_not_enough_even_lst2():
    # lst1 has all odd numbers, lst2 has fewer even numbers than lst1 has odds
    assert exchange([1, 3, 5], [2, 1, 3]) == "NO"

def test_exchange_boundary_even_equals_odd():
    # exactly enough even numbers in lst2 to cover odd numbers in lst1
    # odd = 1 ([1]), even = 1 ([2]) -> even >= odd (1 >= 1) -> "YES"
    assert exchange([1, 2], [2, 1]) == "YES"

def test_exchange_boundary_even_one_less_than_odd():
    # one fewer even number in lst2 than needed
    # odd = 2 ([1, 3]), even = 1 ([2, 1]) -> even >= odd (1 >= 2 is False) -> "NO"
    assert exchange([1, 2, 3], [2, 1, 3]) == "NO"

def test_exchange_negative_numbers():
    # handling negative numbers (oddness in python: -1 % 2 == 1, -2 % 2 == 0)
    # lst1: [-1, 2] -> odd=1, even=1
    # lst2: [-2, 3] -> odd=1, even=1
    # even (1) >= odd (1) -> "YES"
    assert exchange([-1, 2], [-2, 3]) == "YES"

def test_exchange_negative_numbers_no():
    # lst1: [-1, -3] -> odd=2
    # lst2: [-2] -> even=1
    # even (1) >= odd (2) is False -> "NO"
    assert exchange([-1, -3], [-2]) == "NO"

def test_exchange_single_element_lists():
    # Single element lists
    assert exchange([1], [2]) == "YES"
    assert exchange([1], [1]) == "NO"
    assert exchange([2], [1]) == "YES"
    assert exchange([2], [2]) == "YES"
