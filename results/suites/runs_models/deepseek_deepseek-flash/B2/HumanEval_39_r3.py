from solution import prime_fib


def test_first():
    assert prime_fib(1) == 2


def test_second():
    assert prime_fib(2) == 3


def test_third():
    assert prime_fib(3) == 5


def test_gap_case():
    # 8 is a Fibonacci number but not prime -> must be skipped
    assert prime_fib(4) == 13


def test_fifth():
    assert prime_fib(5) == 89


def test_sequence():
    assert [prime_fib(i) for i in range(1, 9)] == [
        2, 3, 5, 13, 89, 233, 1597, 28657
    ]


def test_consistent_repeated_calls():
    assert prime_fib(1) == prime_fib(1)
    assert prime_fib(6) == 233
    assert prime_fib(6) == 233
