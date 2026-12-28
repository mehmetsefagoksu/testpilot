from math import comb

from solution import *


def _brute(n):
    """Reference implementation of the documented behaviour."""
    A = [i * i - i + 1 for i in range(1, n + 1)]
    cnt = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if (A[i] + A[j] + A[k]) % 3 == 0:
                    cnt += 1
    return cnt


def test_n_5_example_from_docstring():
    # a = [1, 3, 7, 13, 21]; the only valid triple is (1, 7, 13)
    assert get_max_triples(5) == 1


def test_n_1_no_triples():
    # a = [1]
    assert get_max_triples(1) == 0


def test_n_2_no_triples():
    # a = [1, 3]
    assert get_max_triples(2) == 0


def test_n_3():
    # a = [1, 3, 7] -> 1 + 3 + 7 = 11, not a multiple of 3
    assert get_max_triples(3) == 0


def test_n_4():
    # a = [1, 3, 7, 13]
    # triples: (1,3,7)=11, (1,3,13)=17, (1,7,13)=21 (valid), (3,7,13)=23
    assert get_max_triples(4) == 1


def test_n_6():
    # a = [1, 3, 7, 13, 21, 31]
    # residues mod 3: 1, 0, 1, 1, 0, 1  -> four 1s and two 0s
    # valid triples must be three elements of residue 1: C(4, 3) = 4
    assert get_max_triples(6) == 4


def test_n_7():
    # a = [1, 3, 7, 13, 21, 31, 43]
    # residues mod 3: 1, 0, 1, 1, 0, 1, 1 -> five 1s and two 0s
    # C(5, 3) = 10
    assert get_max_triples(7) == 10


def test_n_8():
    # a = [1, 3, 7, 13, 21, 31, 43, 57]
    # residues mod 3: 1, 0, 1, 1, 0, 1, 1, 0 -> five 1s and three 0s
    # C(5, 3) + C(3, 3) = 10 + 1 = 11
    assert get_max_triples(8) == 11


def test_n_10_matches_combinatorial_formula():
    n = 10
    res = [(i * i - i + 1) % 3 for i in range(1, n + 1)]
    c1, c0, c2 = res.count(1), res.count(0), res.count(2)
    expected = comb(c1, 3) + comb(c0, 3) + comb(c2, 3) + c1 * c0 * c2
    assert get_max_triples(n) == expected


def test_cubic_growth():
    # the count grows rapidly; spot-check a bigger input against the
    # residue-combinatorics formula for the same generated array
    n = 20
    res = [(i * i - i + 1) % 3 for i in range(1, n + 1)]
    c1, c0, c2 = res.count(1), res.count(0), res.count(2)
    expected = comb(c1, 3) + comb(c0, 3) + comb(c2, 3) + c1 * c0 * c2
    assert get_max_triples(n) == expected
    assert get_max_triples(n) > get_max_triples(10)


def test_matches_brute_force_small_range():
    for n in range(0, 30):
        assert get_max_triples(n) == _brute(n)


def test_n_0():
    assert get_max_triples(0) == 0


def test_negative_inputs():
    assert get_max_triples(-1) == 0
    assert get_max_triples(-5) == 0
