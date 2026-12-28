from solution import skjkasdkd
import pytest

def test_example_1():
    lst = [0,3,2,1,3,5,7,4,5,5,5,2,181,32,4,32,3,2,32,324,4,3]
    assert skjkasdkd(lst) == 10

def test_example_2():
    lst = [1,0,1,8,2,4597,2,1,3,40,1,2,1,2,4,2,5,1]
    assert skjkasdkd(lst) == 25

def test_example_3():
    lst = [1,3,1,32,5107,34,83278,109,163,23,2323,32,30,1,9,3]
    assert skjkasdkd(lst) == 13

def test_example_4():
    lst = [0,724,32,71,99,32,6,0,5,91,83,0,5,6]
    assert skjkasdkd(lst) == 11

def test_example_5():
    lst = [0,81,12,3,1,21]
    assert skjkasdkd(lst) == 3

def test_example_6():
    lst = [0,8,1,2,1,7]
    assert skjkasdkd(lst) == 7

def test_single_prime():
    lst = [2]
    assert skjkasdkd(lst) == 2

def test_single_non_prime():
    lst = [1]
    assert skjkasdkd(lst) == 0

def test_all_primes():
    lst = [2, 3, 5, 7, 11]
    assert skjkasdkd(lst) == 1 + 3 + 5 + 7 + 2

def test_all_non_primes():
    lst = [4, 6, 8, 9, 10]
    assert skjkasdkd(lst) == 0

def test_largest_prime_is_two_digit():
    lst = [1, 4, 9, 13, 17]
    assert skjkasdkd(lst) == 1 + 7

def test_largest_prime_is_three_digit():
    lst = [1, 4, 9, 101, 99]
    assert skjkasdkd(lst) == 1 + 0 + 1

def test_negative_numbers():
    lst = [-1, -2, -3, -5]
    assert skjkasdkd(lst) == 5

def test_zero_and_negative():
    lst = [0, -1, -3, 2]
    assert skjkasdkd(lst) == 2

def test_duplicate_primes():
    lst = [3, 7, 7, 5, 5, 5]
    assert skjkasdkd(lst) == 7

def test_prime_2_is_smallest():
    lst = [2, 1, 1]
    assert skjkasdkd(lst) == 2

def test_large_prime():
    lst = [1, 2, 3, 1000003]
    assert skjkasdkd(lst) == 1 + 0 + 0 + 0 + 0 + 0 + 3

def test_prime_with_0_digits():
    lst = [0, 0, 0, 0]
    assert skjkasdkd(lst) == 0
