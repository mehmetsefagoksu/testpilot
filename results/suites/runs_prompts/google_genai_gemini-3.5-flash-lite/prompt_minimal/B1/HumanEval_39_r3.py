from solution import prime_fib

def test_prime_fib_examples():
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89

def test_prime_fib_additional():
    # 6th prime Fibonacci number is 233
    assert prime_fib(6) == 233
    # 7th prime Fibonacci number is 1597
    assert prime_fib(7) == 1597
