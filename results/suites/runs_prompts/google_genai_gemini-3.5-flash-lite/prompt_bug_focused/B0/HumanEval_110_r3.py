from solution import exchange

def test_exchange_example_yes():
    # Example from docstring: lst1 has two odds, lst2 has two evens (2 and 4)
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_exchange_example_no():
    # Example from docstring: lst1 has two odds, lst2 has one even (4)
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_exchange_lst1_already_all_even():
    # 0 odds in lst1, even >= odd (0 >= 0) is True
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_exchange_exact_even_count():
    # lst1 has 2 odds, lst2 has exactly 2 evens
    assert exchange([1, 3], [2, 4]) == "YES"

def test_exchange_more_evens_than_odds():
    # lst1 has 1 odd, lst2 has 3 evens
    assert exchange([1], [2, 4, 6]) == "YES"

def test_exchange_fewer_evens_than_odds():
    # lst1 has 2 odds, lst2 has 1 even
    assert exchange([1, 3], [2]) == "NO"

def test_exchange_all_odds_in_lst1_no_evens_in_lst2():
    # lst1 has 3 odds, lst2 has 0 evens
    assert exchange([1, 3, 5], [1, 3, 5]) == "NO"

def test_exchange_negative_numbers():
    # Testing negative numbers behavior with modulo operator
    # -1 % 2 == 1 (odd), -2 % 2 == 0 (even)
    assert exchange([-1, 2], [-2, 3]) == "YES"
    assert exchange([-1, -3], [-2]) == "YES"
    assert exchange([-1], [-3]) == "NO"

def test_exchange_single_elements():
    assert exchange([1], [2]) == "YES"
    assert exchange([1], [1]) == "NO"
    assert exchange([2], [1]) == "YES"
