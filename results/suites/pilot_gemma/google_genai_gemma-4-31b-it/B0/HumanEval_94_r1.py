import pytest
from solution import *

def test_example_1():
    """Test the first example provided in the docstring."""
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    # Largest prime is 181, sum of digits is 1 + 8 + 1 = 10
    assert skjkasdkd(lst) == 10

def test_example_2():
    """Test the second example provided in the docstring."""
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    # Largest prime is 4597, sum of digits is 4 + 5 + 9 + 7 = 25
    assert skjkasdkd(lst) == 25

def test_example_3():
    """Test the third example provided in the docstring."""
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    # Largest prime is 5107, sum of digits is 5 + 1 + 0 + 7 = 13
    assert skjkasdkd(lst) == 13

def test_example_4():
    """Test the fourth example provided in the docstring."""
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    # Largest prime is 83, sum of digits is 8 + 3 = 11
    assert skjkasdkd(lst) == 11

def test_example_5():
    """Test the fifth example provided in the docstring."""
    lst = [0, 81, 12, 3, 1, 21]
    # Largest prime is 3, sum of digits is 3
    assert skjkasdkd(lst) == 3

def test_example_6():
    """Test the sixth example provided in the docstring."""
    lst = [0, 8, 1, 2, 1, 7]
    # Largest prime is 7, sum of digits is 7
    assert skjkasdkd(lst) == 7

def test_empty_list():
    """Test an empty list input."""
    # maxx remains 0, sum of digits of "0" is 0
    assert skjkasdkd([]) == 0

def test_no_primes():
    """Test a list containing no primes greater than 1."""
    # 4, 6, 8, 10 are not prime. maxx remains 0.
    assert skjkasdkd([4, 6, 8, 10]) == 0

def test_only_zeros():
    """Test a list containing only zeros."""
    # 0 > 0 is false, maxx remains 0.
    assert skjkasdkd([0, 0, 0]) == 0

def test_only_ones():
    """Test a list containing only ones."""
    # 1 > 0 is true and isPrime(1) returns True in this implementation.
    # maxx becomes 1, sum of digits is 1.
    assert skjkasdkd([1, 1, 1]) == 1

def test_negatives():
    """Test a list containing negative numbers."""
    # Negative numbers are not > maxx (0), so they are ignored.
    assert skjkasdkd([-2, -3, -5, -7]) == 0

def test_mixed_negatives_and_primes():
    """Test a list with negative numbers and positive primes."""
    # Max prime is 11, sum of digits is 1 + 1 = 2
    assert skjkasdkd([-10, 2, 11, -50]) == 2

def test_single_prime():
    """Test a list with a single prime number."""
    assert skjkasdkd([13]) == 4

def test_large_prime():
    """Test a list with a large prime number."""
    # 104729 is the 10,000th prime. Sum: 1+0+4+7+2+9 = 23
    assert skjkasdkd([104729]) == 23

def test_non_prime_large_number():
    """Test a list with a large non-prime number."""
    # 10000 is not prime, maxx remains 0.
    assert skjkasdkd([10000]) == 0
