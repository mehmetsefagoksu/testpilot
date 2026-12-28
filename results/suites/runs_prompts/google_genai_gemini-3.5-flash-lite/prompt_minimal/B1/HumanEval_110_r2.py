from solution import exchange

def test_exchange_example1():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_exchange_example2():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_exchange_all_even_lst1():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_exchange_not_enough_even_in_lst2():
    assert exchange([1, 3, 5], [2]) == "NO"

def test_exchange_enough_even_in_lst2():
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"
