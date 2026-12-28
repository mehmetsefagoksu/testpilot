from solution import prime_fib

def test_prime_fib_examples():
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89

def test_prime_fib_additional():
    # Additional Fibonacci primes:
    # 6th: 233
    # 7th: 1597
    # 8th: 28657
    assert prime_fib(6) == 233
    assert prime_fib(7) == 1597
    assert prime_fib(8) == 28657
