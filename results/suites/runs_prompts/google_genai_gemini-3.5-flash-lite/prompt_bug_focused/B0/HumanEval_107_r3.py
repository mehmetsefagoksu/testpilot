from solution import even_odd_palindrome

def test_example_1():
    # n = 3: palindromes are 1, 2, 3 -> even: 2 (1), odd: 1, 3 (2) -> (1, 2)
    assert even_odd_palindrome(3) == (1, 2)

def test_example_2():
    # n = 12: palindromes 1..9, 11 -> even: 2, 4, 6, 8 (4), odd: 1, 3, 5, 7, 9, 11 (6) -> (4, 6)
    assert even_odd_palindrome(12) == (4, 6)

def test_minimum_bound_n_1():
    # n = 1: range(1, 2) -> 1 -> palindrome is 1 (odd) -> (0, 1)
    assert even_odd_palindrome(1) == (0, 1)

def test_n_2():
    # n = 2: range(1, 3) -> 1 (odd), 2 (even) -> (1, 1)
    assert even_odd_palindrome(2) == (1, 1)

def test_n_9():
    # n = 9: all single-digit numbers 1..9 are palindromes (1,2,3,4,5,6,7,8,9)
    # Evens: 2, 4, 6, 8 (4)
    # Odds: 1, 3, 5, 7, 9 (5)
    assert even_odd_palindrome(9) == (4, 5)

def test_n_10():
    # n = 10: 10 is not a palindrome. Should match n=9 result.
    assert even_odd_palindrome(10) == (4, 5)

def test_n_11():
    # n = 11: adds 11 (even palindrome) -> (5, 5)
    assert even_odd_palindrome(11) == (5, 5)

def test_larger_boundary_two_digits():
    # Test around 99 and 100
    # 99 is a palindrome (odd, since 99 is odd? Wait, 99 is odd!)
    # Let's check n=99 vs n=100
    res_99 = even_odd_palindrome(99)
    res_100 = even_odd_palindrome(100)
    # 100 is not a palindrome, so res_100 should equal res_99
    assert res_99 == res_100

def test_three_digit_palindrome():
    # 101 is an odd palindrome
    res_100 = even_odd_palindrome(100)
    res_101 = even_odd_palindrome(101)
    # 101 is odd palindrome, so odd count should increase by 1, even count stay same
    assert res_101 == (res_100[0], res_100[1] + 1)
