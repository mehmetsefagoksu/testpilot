from solution import skjkasdkd

def test_examples():
    assert skjkasdkd([0,3,2,1,3,5,7,4,5,5,5,2,181,32,4,32,3,2,32,324,4,3]) == 10
    assert skjkasdkd([1,0,1,8,2,4597,2,1,3,40,1,2,1,2,4,2,5,1]) == 25
    assert skjkasdkd([1,3,1,32,5107,34,83278,109,163,23,2323,32,30,1,9,3]) == 13
    assert skjkasdkd([0,724,32,71,99,32,6,0,5,91,83,0,5,6]) == 11
    assert skjkasdkd([0,81,12,3,1,21]) == 3
    assert skjkasdkd([0,8,1,2,1,7]) == 7

def test_no_primes_or_only_non_primes():
    # 1 is considered prime by the helper function's range logic (empty loop), so [0, 1] results in maxx = 1 -> sum = 1
    assert skjkasdkd([0, 1, 4, 6, 8]) == 1
    assert skjkasdkd([4, 6, 8, 9]) == 0

def test_single_element():
    assert skjkasdkd([11]) == 2
    assert skjkasdkd([4]) == 0

def test_multiple_primes_ordering():
    assert skjkasdkd([3, 7, 5]) == 7
    assert skjkasdkd([19, 2, 13]) == 10

def test_digit_sums_larger_numbers():
    assert skjkasdkd([4597]) == 25
    assert skjkasdkd([5107]) == 13
