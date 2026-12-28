from solution import skjkasdkd

def test_examples():
    assert skjkasdkd([0,3,2,1,3,5,7,4,5,5,5,2,181,32,4,32,3,2,32,324,4,3]) == 10
    assert skjkasdkd([1,0,1,8,2,4597,2,1,3,40,1,2,1,2,4,2,5,1]) == 25
    assert skjkasdkd([1,3,1,32,5107,34,83278,109,163,23,2323,32,30,1,9,3]) == 13
    assert skjkasdkd([0,724,32,71,99,32,6,0,5,91,83,0,5,6]) == 11
    assert skjkasdkd([0,81,12,3,1,21]) == 3
    assert skjkasdkd([0,8,1,2,1,7]) == 7

def test_single_prime():
    assert skjkasdkd([7]) == 7
    assert skjkasdkd([11]) == 2

def test_prime_with_multiple_digits():
    assert skjkasdkd([13]) == 4  # 1 + 3 = 4
    assert skjkasdkd([19]) == 10 # 1 + 9 = 10
