from solution import exchange

def test_exchange_example_yes():
    # Example from docstring resulting in "YES"
    # lst1 has 2 odds ([1, 3]), lst2 has 2 evens ([2, 4]), even >= odd (2 >= 2) -> "YES"
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_exchange_example_no():
    # Example from docstring resulting in "NO"
    # lst1 has 2 odds ([1, 3]), lst2 has 1 even ([4]), even >= odd (1 >= 2 is False) -> "NO"
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_exchange_lst1_already_all_even():
    # lst1 has 0 odds, so even (any amount) >= 0 is always True
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_exchange_lst2_no_evens():
    # lst1 has odd numbers, lst2 has no even numbers to exchange
    assert exchange([1, 3], [1, 3, 5]) == "NO"

def test_exchange_exact_even_count():
    # lst1 has 3 odds, lst2 has exactly 3 evens
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"

def test_exchange_more_evens_than_odds():
    # lst1 has 1 odd, lst2 has multiple evens
    assert exchange([1], [2, 4, 6]) == "YES"

def test_exchange_negative_numbers():
    # Testing with negative odd and even numbers
    # lst1: [-1, -3] (2 odds), lst2: [-2, -4] (2 evens) -> "YES"
    assert exchange([-1, -2, -3, -4], [-1, -2, -3, -4]) == "YES"
    # lst1: [-1, 2] (1 odd), lst2: [-3, -5] (0 evens) -> "NO"
    assert exchange([-1, 2], [-3, -5]) == "NO"

def test_exchange_single_element_lists():
    assert exchange([1], [2]) == "YES"
    assert exchange([1], [1]) == "NO"
    assert exchange([2], [1]) == "YES"
