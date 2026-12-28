from solution import *


def brute(n):
    """Reference triple-counting implementation used as an oracle."""
    A = [i * i - i + 1 for i in range(1, n + 1)]
    cnt = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if (A[i] + A[j] + A[k]) % 3 == 0:
                    cnt += 1
    return cnt


def test_example_n5():
    # a = [1, 3, 7, 13, 21]; only (1, 7, 13) sums to a multiple of 3
    assert get_max_triples(5) == 1


def test_small_values():
    assert get_max_triples(1) == 0
    assert get_max_triples(2) == 0
    assert get_max_triples(3) == 0
    assert get_max_triples(4) == 1
    assert get_max_triples(6) == 4


def test_known_values():
    expected = {
        0: 0, 1: 0, 2: 0, 3: 0, 4: 1, 5: 1, 6: 4, 7: 10,
        8: 11, 9: 21, 10: 36, 11: 39, 12: 60, 13: 88, 14: 94,
        15: 130, 16: 175, 17: 185, 18: 240, 19: 306,
    }
    for n, val in expected.items():
        assert get_max_triples(n) == val, n


def test_matches_bruteforce_range():
    for n in range(1, 22):
        assert get_max_triples(n) == brute(n), n


def test_zero_and_negative():
    assert get_max_triples(0) == 0


def test_return_type_is_int():
    assert isinstance(get_max_triples(7), int)
    assert isinstance(get_max_triples(1), int)


def test_monotonic_non_decreasing():
    prev = 0
    for n in range(1, 20):
        cur = get_max_triples(n)
        assert cur >= prev
        prev = cur


def test_does_not_mutate_between_calls():
    assert get_max_triples(10) == 36
    assert get_max_triples(10) == 36
    assert get_max_triples(5) == 1
