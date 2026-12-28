from solution import exchange

def test_exchange_examples():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_exchange_already_even():
    assert exchange([2, 4], [1, 3]) == "YES"

def test_exchange_even_equals_odd():
    assert exchange([1, 3], [2, 4]) == "YES"

def test_exchange_even_less_than_odd():
    assert exchange([1, 3, 5], [2]) == "NO"
