from solution import skjkasdkd


def test_example_1():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    assert skjkasdkd(lst) == 10


def test_example_2():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    assert skjkasdkd(lst) == 25


def test_example_3():
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    assert skjkasdkd(lst) == 13


def test_example_4():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    assert skjkasdkd(lst) == 11


def test_example_5():
    lst = [0, 81, 12, 3, 1, 21]
    assert skjkasdkd(lst) == 3


def test_example_6():
    lst = [0, 8, 1, 2, 1, 7]
    assert skjkasdkd(lst) == 7


def test_single_prime():
    assert skjkasdkd([2]) == 2
    assert skjkasdkd([3]) == 3
    assert skjkasdkd([7]) == 7


def test_empty_list_returns_zero():
    # empty input: maxx stays 0, so the digit sum is 0
    assert skjkasdkd([]) == 0


def test_only_zero_and_composites_returns_zero():
    # no value greater than maxx=0 passes isPrime, maxx stays 0 -> 0
    assert skjkasdkd([0, 0, 4, 6, 8, 9]) == 0


def test_one_is_treated_as_largest_when_no_real_prime():
    # isPrime(1) is True in this implementation (empty trial-division loop),
    # so a list containing only 0 and 1 yields maxx = 1 -> digit sum 1
    assert skjkasdkd([0, 1, 1, 0]) == 1


def test_composites_with_one():
    assert skjkasdkd([4, 6, 8, 9, 0, 0, 1]) == 1


def test_largest_prime_selected_not_last():
    # 97 and 11 present, largest is 97 -> 9 + 7 = 16
    assert skjkasdkd([97, 11, 13, 2]) == 16


def test_prime_at_end():
    assert skjkasdkd([1, 4, 6, 8, 10, 2, 5]) == 5


def test_square_of_prime_is_composite():
    # 49 = 7*7 must be rejected; largest prime is 7
    assert skjkasdkd([49, 7]) == 7
    # 121 = 11*11 must be rejected; largest prime is 11 -> 1 + 1
    assert skjkasdkd([121, 11]) == 2


def test_prime_just_below_square():
    # 24 = 2*3*4 -> composite, 23 prime -> 2 + 3
    assert skjkasdkd([24, 23]) == 5


def test_two_digit_prime():
    # 19 -> 1 + 9
    assert skjkasdkd([19]) == 10


def test_large_prime_digit_sum():
    # 99991 is prime -> 9+9+9+9+1 = 37
    assert skjkasdkd([99991]) == 37


def test_duplicates_of_largest_prime():
    assert skjkasdkd([13, 13, 13]) == 4
