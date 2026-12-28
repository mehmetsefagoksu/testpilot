from solution import *


def _brute(n):
    """Independent reference: build the array and count all valid triples."""
    a = [i * i - i + 1 for i in range(1, n + 1)]
    count = 0
    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            for k in range(j + 1, len(a)):
                if (a[i] + a[j] + a[k]) % 3 == 0:
                    count += 1
    return count


# --- docstring / tiny inputs -------------------------------------------------

def test_docstring_example():
    # a = [1, 3, 7, 13, 21]; only the triple (1, 7, 13) sums to 21 (multiple of 3)
    assert get_max_triples(5) == 1


def test_n_equals_1():
    assert get_max_triples(1) == 0


def test_n_equals_2():
    assert get_max_triples(2) == 0


def test_n_equals_3():
    # a = [1, 3, 7]; the single triple sums to 11 -> not a multiple of 3
    assert get_max_triples(3) == 0


def test_n_equals_4():
    # a = [1, 3, 7, 13]: triple sums 11, 17, 21, 23 -> only 21 qualifies
    assert get_max_triples(4) == 1


def test_below_triple_threshold_is_zero():
    assert get_max_triples(1) == 0
    assert get_max_triples(2) == 0


# --- hard-coded exact expected values --------------------------------------

def test_hardcoded_small_values():
    expected = {
        1: 0,
        2: 0,
        3: 0,
        4: 1,
        5: 1,
        6: 4,
        7: 10,
        8: 11,
        9: 21,
    }
    for n, exp in expected.items():
        assert get_max_triples(n) == exp, f"n={n}"


def test_hardcoded_mid_values():
    expected = {
        10: 36,
        11: 39,
        12: 60,
        13: 88,
        14: 94,
    }
    assert get_max_triples(10) == expected[10]
    assert get_max_triples(11) == expected[11]
    assert get_max_triples(12) == expected[12]
    assert get_max_triples(13) == expected[13]
    assert get_max_triples(14) == expected[14]


def test_hardcoded_large_values():
    expected = {
        20: 321,
        21: 399,
        22: 490,
        23: 511,
        24: 616,
    }
    for n, exp in expected.items():
        assert get_max_triples(n) == exp, f"n={n}"


# --- cross-checks against an independent brute-force reference --------------

def test_matches_reference_for_all_small_n():
    for n in range(1, 15):
        assert get_max_triples(n) == _brute(n), f"n={n}"


def test_n_equals_6():
    assert get_max_triples(6) == _brute(6)


def test_n_equals_7():
    # a = [1, 3, 7, 13, 21, 31, 43]
    assert get_max_triples(7) == _brute(7)


def test_n_equals_8():
    assert get_max_triples(8) == _brute(8)


def test_n_equals_10():
    assert get_max_triples(10) == _brute(10)


def test_n_equals_11():
    assert get_max_triples(11) == _brute(11)


def test_n_equals_12():
    assert get_max_triples(12) == _brute(12)


def test_n_equals_15():
    assert get_max_triples(15) == _brute(15)


def test_n_equals_20():
    assert get_max_triples(20) == _brute(20)


def test_known_large_value():
    assert get_max_triples(30) == _brute(30)


# --- structural properties --------------------------------------------------

def test_monotone_non_decreasing():
    prev = 0
    for n in range(1, 16):
        cur = get_max_triples(n)
        assert cur >= prev
        prev = cur


def test_result_grows_above_zero_for_n_at_least_4():
    # For n >= 4 there is always at least one valid triple.
    for n in range(4, 15):
        assert get_max_triples(n) >= 1


def test_returns_int():
    result = get_max_triples(7)
    assert isinstance(result, int)
    assert not isinstance(result, bool)


def test_larger_n_returns_positive_int():
    result = get_max_triples(16)
    assert isinstance(result, int)
    assert result > 0


def test_deterministic_repeat_call():
    assert get_max_triples(9) == get_max_triples(9)


def test_count_bounded_by_number_of_triples():
    # Sanity bound: the answer cannot exceed C(n, 3).
    from math import comb
    for n in range(1, 15):
        assert 0 <= get_max_triples(n) <= comb(n, 3)
