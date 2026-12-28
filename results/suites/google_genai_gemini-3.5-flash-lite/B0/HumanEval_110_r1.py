from solution import exchange

def test_exchange_example_yes():
    # Example where exchange is possible
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_exchange_example_no():
    # Example where exchange is not possible
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_exchange_already_all_even():
    # lst1 already contains only even numbers (0 odds, 0 evens needed from lst2)
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_exchange_all_odd_lst1_exact_evens_lst2():
    # lst1 has 3 odds, lst2 has 3 evens
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"

def test_exchange_all_odd_lst1_insufficient_evens_lst2():
    # lst1 has 3 odds, lst2 has only 2 evens
    assert exchange([1, 3, 5], [2, 4, 1]) == "NO"

def test_exchange_single_element_yes():
    # Single odd element in lst1, single even in lst2
    assert exchange([1], [2]) == "YES"

def test_exchange_single_element_no():
    # Single odd element in lst1, single odd in lst2
    assert exchange([1], [3]) == "NO"

def test_exchange_negative_numbers():
    # Test handling of negative numbers
    # lst1 has [-1, -3] (2 odds), lst2 has [-2, -4, 5] (2 evens) -> even < odd -> "NO"
    assert exchange([-1, -3], [-2, -4, 5]) == "NO"
    # lst1 has [-1] (1 odd), lst2 has [-2] (1 even) -> even >= odd -> "YES"
    assert exchange([-1], [-2]) == "YES"
