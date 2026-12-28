from solution import skjkasdkd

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

def test_empty_list():
    lst = []
    assert skjkasdkd(lst) == 0

def test_no_primes():
    lst = [1,4,6,8,10,12,14,16,18,20]
    assert skjkasdkd(lst) == 0

def test_single_prime():
    lst = [2]
    assert skjkasdkd(lst) == 2

def test_single_non_prime():
    lst = [4]
    assert skjkasdkd(lst) == 0

def test_multiple_primes_same_value():
    lst = [3,5,3,5,3]
    assert skjkasdkd(lst) == 5

def test_negative_numbers():
    lst = [-2, -3, -5, -7]
    assert skjkasdkd(lst) == 7

def test_large_prime():
    lst = [1000000007]
    assert skjkasdkd(lst) == 8

def test_zero_and_small_primes():
    lst = [0,0,0,2,3,5,7]
    assert skjkasdkd(lst) == 7

def test_two_primes_max_digit_sum():
    lst = [11, 13, 17, 19, 23, 29]
    assert skjkasdkd(lst) == 11

def test_all_non_prime_max_digit_sum():
    lst = [99, 91, 83, 71, 59, 47]
    assert skjkasdkd(lst) == 11

def test_single_element_prime():
    lst = [5]
    assert skjkasdkd(lst) == 5

def test_single_element_non_prime():
    lst = [9]
    assert skjkasdkd(lst) == 0

def test_large_list_small_primes():
    lst = [2]*100 + [3]*100
    assert skjkasdkd(lst) == 3

def test_prime_with_digit_sum_one():
    lst = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    assert skjkasdkd(lst) == 16

def test_very_large_prime():
    lst = [999983]  # 999983 is prime
    assert skjkasdkd(lst) == 47
