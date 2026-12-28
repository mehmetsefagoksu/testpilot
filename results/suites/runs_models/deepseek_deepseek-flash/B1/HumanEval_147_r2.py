import itertools

from solution import get_max_triples


def brute(n):
    a = [i * i - i + 1 for i in range(1, n + 1)]
    return sum(
        1
        for c in itertools.combinations(a, 3)
        if sum(c) % 3 == 0
    )


def residue_based(n):
    # a[i] mod 3 == 1 for i % 3 in (0, 1); == 0 for i % 3 == 2
    # triples with sum divisible by 3: all ones (1+1+1) or all zeros (0+0+0)
    ones = sum(1 for i in range(1, n + 1) if i % 3 in (0, 1))
    zeros = n - ones
    return ones * (ones - 1) * (ones - 2) // 6 + zeros * (zeros - 1) * (zeros - 2) // 6


def test_docstring_example():
    assert get_max_triples(5) == 1


def test_n_equals_1():
    assert get_max_triples(1) == 0


def test_n_equals_2():
    assert get_max_triples(2) == 0


def test_n_equals_3():
    # a = [1, 3, 7] -> sum 11 not divisible by 3
    assert get_max_triples(3) == 0


def test_n_equals_4():
    assert get_max_triples(4) == 1


def test_n_equals_6():
    assert get_max_triples(6) == 4


def test_n_equals_7():
    assert get_max_triples(7) == 10


def test_n_equals_8():
    assert get_max_triples(8) == 11


def test_n_equals_9():
    assert get_max_triples(9) == 21


def test_n_equals_10():
    assert get_max_triples(10) == 36


def test_returns_int():
    assert isinstance(get_max_triples(5), int)


def test_matches_formula_small():
    for n in range(1, 20):
        assert get_max_triples(n) == residue_based(n)


def test_matches_brute_force_small():
    for n in range(1, 15):
        assert get_max_triples(n) == brute(n)


def test_zero_returns_zero():
    assert get_max_triples(0) == 0


def test_negative_returns_zero():
    assert get_max_triples(-3) == 0
