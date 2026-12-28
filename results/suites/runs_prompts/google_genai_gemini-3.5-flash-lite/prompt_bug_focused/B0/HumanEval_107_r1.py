from solution import even_odd_palindrome

def test_even_odd_palindrome_example_1():
    # n = 3 -> Palindromes: 1 (odd), 2 (even), 3 (odd)
    # Even: 2 (count 1), Odd: 1, 3 (count 2)
    assert even_odd_palindrome(3) == (1, 2)

def test_even_odd_palindrome_example_2():
    # n = 12 -> Palindromes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11
    # Even palindromes: 2, 4, 6, 8 (4 total)
    # Odd palindromes: 1, 3, 5, 7, 9, 11 (6 total)
    assert even_odd_palindrome(12) == (4, 6)

def test_even_odd_palindrome_minimum_bound():
    # n = 1 -> range(1, 2) -> palindrome 1 (odd)
    assert even_odd_palindrome(1) == (0, 1)

def test_even_odd_palindrome_n_2():
    # n = 2 -> range(1, 3) -> palindromes 1 (odd), 2 (even)
    assert even_odd_palindrome(2) == (1, 1)

def test_even_odd_palindrome_double_digit_boundary():
    # n = 10 -> palindromes: 1-9 (all odd except 2,4,6,8)
    # even: 2, 4, 6, 8 (4)
    # odd: 1, 3, 5, 7, 9 (5)
    assert even_odd_palindrome(10) == (4, 5)

def test_even_odd_palindrome_includes_double_digit_palindromes():
    # n = 11 -> palindromes: 1..9, 11
    # even: 2, 4, 6, 8 (4)
    # odd: 1, 3, 5, 7, 9, 11 (6)
    assert even_odd_palindrome(11) == (4, 6)

def test_even_odd_palindrome_triple_digit():
    # Test up to 100 to catch any loops or string conversion edge cases
    # 100 itself is not a palindrome. 99 is an odd palindrome. 22 is an even palindrome.
    result = even_odd_palindrome(100)
    # Let's verify manually or via known properties:
    # 1-digit palindromes: 1,2,3,4,5,6,7,8,9 (4 even: 2,4,6,8; 5 odd: 1,3,5,7,9)
    # 2-digit palindromes: 11, 22, 33, 44, 55, 66, 77, 88, 99 (all odd? Wait, 22, 44, 66, 88 are even!)
    # 2-digit even palindromes: 22, 44, 66, 88 (4)
    # 2-digit odd palindromes: 11, 33, 53?, 55, 77, 99 (5)
    # Total even: 4 (1-digit) + 4 (2-digit) = 8
    # Total odd: 5 (1-digit) + 5 (2-digit) = 10
    assert result == (8, 10)

def test_even_odd_palindrome_upper_bound():
    # Test maximum constraint n = 10^3 (1000)
    # 1000 is not a palindrome.
    # Let's just ensure it runs correctly and returns a tuple of two integers.
    res = even_odd_palindrome(1000)
    assert isinstance(res, tuple)
    assert len(res) == 2
    assert isinstance(res[0], int)
    assert isinstance(res[1], int)
    # Specific known check for 1000: 999 is the last 3-digit palindrome (odd).
    # 999 is odd. Let's make sure total count sum matches expected total palindromes up to 1000.
    # Total 1-digit (9) + 2-digit (9) + 3-digit palindromes (9 * 10 = 90) = 108 palindromes total.
    # 8 + 10 + 90 = 108.
    assert res[0] + res[1] == 108
