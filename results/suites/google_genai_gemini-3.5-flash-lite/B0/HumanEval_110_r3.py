from solution import exchange

def test_exchange_example_yes():
    # Example where exchange makes lst1 all even
    # lst1 has two odds ([1, 3]), lst2 has two evens ([2, 4]) -> even >= odd (2 >= 2)
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_exchange_example_no():
    # Example where exchange is not possible
    # lst1 has two odds ([1, 3]), lst2 has zero evens ([1, 5, 3, 4] wait: 4 is even, so even=1)
    # actually lst2 here has 4 as even, but lst1 has 1, 3 (2 odds). even(1) < odd(2) -> "NO"
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_exchange_lst1_already_all_even():
    # lst1 has zero odds, so even >= odd (anything >= 0) is always True
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_exchange_exact_even_count():
    # lst1 has 2 odds, lst2 has 2 evens
    assert exchange([1, 3], [2, 4]) == "YES"

def test_exchange_not_enough_evens():
    # lst1 has 2 odds, lst2 has 1 even -> "NO"
    assert exchange([1, 3], [1, 2, 5]) == "NO"

def test_exchange_single_elements_yes():
    assert exchange([1], [2]) == "YES"

def test_exchange_single_elements_no():
    assert exchange([1], [1]) == "NO"

def test_exchange_negative_numbers():
    # Testing negative numbers behavior with modulo
    # -1 is odd (-1 % 2 == 1), -2 is even (-2 % 2 == 0)
    assert exchange([-1, 2], [-2, 3]) == "YES"
    assert exchange([-1, -3], [-1, -3]) == "NO"
