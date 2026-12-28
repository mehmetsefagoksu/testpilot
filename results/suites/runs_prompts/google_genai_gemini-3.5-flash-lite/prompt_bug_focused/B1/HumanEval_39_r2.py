from solution import prime_fib

def test_prime_fib_examples():
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89

def test_prime_fib_additional():
    assert prime_fib(6) == 233
    assert prime_fib(7) == 1597
    assert prime_fib(8) == 28657
    assert prime_fib(9) == 514229
