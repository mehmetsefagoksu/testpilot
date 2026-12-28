from solution import exchange

def test_exchange_examples():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_exchange_additional():
    # lst1 already all even
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"
    # lst1 all odd, lst2 has enough evens
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"
    # lst1 all odd, lst2 doesn't have enough evens
    assert exchange([1, 3, 5], [2, 1, 1]) == "NO"
    # even == odd
    assert exchange([1, 3], [2, 4]) == "YES"
