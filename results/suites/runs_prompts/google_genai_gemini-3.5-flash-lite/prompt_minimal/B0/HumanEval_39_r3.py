import pytest
from solution import prime_fib


@pytest.mark.parametrize(
    "n, expected",
    [
        (1, 2),
        (2, 3),
        (3, 5),
        (4, 13),
        (5, 89),
    ],
)
def test_prime_fib(n, expected):
    assert prime_fib(n) == expected
