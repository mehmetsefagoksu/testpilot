from solution import skjkasdkd

def test_examples():
    assert skjkasdkd([0,3,2,1,3,5,7,4,5,5,5,2,181,32,4,32,3,2,32,324,4,3]) == 10
    assert skjkasdkd([1,0,1,8,2,4597,2,1,3,40,1,2,1,2,4,2,5,1]) == 25
    assert skjkasdkd([1,3,1,32,5107,34,83278,109,163,23,2323,32,30,1,9,3]) == 13
    assert skjkasdkd([0,724,32,71,99,32,6,0,5,91,83,0,5,6]) == 11
    assert skjkasdkd([0,81,12,3,1,21]) == 3
    assert skjkasdkd([0,8,1,2,1,7]) == 7

def test_prime_edge_cases_and_numbers():
    # Note: isPrime(1) returns True because range(2, int(1**0.5)+1) is empty range(2, 2) which doesn't execute loop!
    # So `isPrime(1)` returns True in this implementation! Let's test that behaviour:
    assert skjkasdkd([0, 1]) == 1
    # Smallest primes: 2
    assert skjkasdkd([2]) == 2
    # Composite number only / numbers <= 0
    assert skjkasdkd([0, 4, 6, 8, 9]) == 0
    # Multiple primes, picking the largest
    assert skjkasdkd([2, 3, 5]) == 5
    assert skjkasdkd([5, 3, 2]) == 5
    # Prime with multiple digits
    assert skjkasdkd([11]) == 2  # 1 + 1
    assert skjkasdkd([13]) == 4  # 1 + 3
    # Check isPrime implementation for numbers like 4 (should return False) and 9 (False)
    assert skjkasdkd([4, 9, 7]) == 7
    # Check prime square root boundary (e.g., 9 is 3^2, 25 is 5^2, etc.)
    assert skjkasdkd([25, 7]) == 7
    assert skjkasdkd([9, 11]) == 2
