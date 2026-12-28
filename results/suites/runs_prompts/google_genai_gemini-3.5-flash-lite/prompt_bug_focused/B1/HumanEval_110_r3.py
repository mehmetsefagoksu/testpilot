from solution import *

def test_example_1():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_example_2():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_lst1_already_all_even():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_even_ge_odd_exact():
    # odd count in lst1 = 2, even count in lst2 = 2 (2 >= 2 -> YES)
    assert exchange([1, 3], [2, 4]) == "YES"

def test_even_ge_odd_excess():
    # odd count in lst1 = 2, even count in lst2 = 3 (3 >= 2 -> YES)
    assert exchange([1, 3], [2, 4, 6]) == "YES"

def test_even_lt_odd():
    # odd count in lst1 = 2, even count in lst2 = 1 (1 >= 2 is False -> NO)
    assert exchange([1, 3], [2]) == "NO"

def test_negative_numbers():
    # -1, -3 are odd; -2, -4 are even
    assert exchange([-1, -3], [-2, -4]) == "YES"
    assert exchange([-1, -3], [-1, -3]) == "NO"

def test_mixed_even_odd_in_lst1():
    # lst1 has both even and odd, check odd counting
    # [1, 2, 3] has 2 odds ([1, 3]), lst2 has 2 evens ([2, 4]) -> YES
    assert exchange([1, 2, 3], [2, 4]) == "YES"
    # [1, 2, 3] has 2 odds, lst2 has 1 even ([2]) -> NO
    assert exchange([1, 2, 3], [2]) == "NO"

def test_zero_handling():
    # 0 is even
    assert exchange([1], [0]) == "YES"
    assert exchange([1, 3], [0]) == "NO"
