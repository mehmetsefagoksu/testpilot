from solution import get_max_triples


def brute(n):
    """Reference implementation: count triples i < j < k with sum divisible by 3."""
    A = [i * i - i + 1 for i in range(1, n + 1)]
    c = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if (A[i] + A[j] + A[k]) % 3 == 0:
                    c += 1
    return c


def test_n_zero():
    assert get_max_triples(0) == 0


def test_n_one():
    assert get_max_triples(1) == 0


def test_n_two():
    assert get_max_triples(2) == 0


def test_n_three():
    assert get_max_triples(3) == 0


def test_n_four():
    # a = [1, 3, 7, 13]; (1, 3, 7) does not work, (1, 3, 13) = 17,
    # (1, 7, 13) = 21 -> valid, (3, 7, 13) = 23
    assert get_max_triples(4) == 1


def test_n_five():
    # docstring example: a = [1, 3, 7, 13, 21], only (1, 7, 13)
    assert get_max_triples(5) == 1


def test_n_six():
    assert get_max_triples(6) == 4


def test_n_ten():
    assert get_max_triples(10) == 36


def test_matches_brute_force_small():
    for n in range(0, 15):
        assert get_max_triples(n) == brute(n), n


def test_large_n():
    assert get_max_triples(100) == brute(100)
