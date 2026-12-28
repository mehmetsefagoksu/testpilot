from solution import get_max_triples

def test_n_1():
    # Length 1: no triples can be formed (need 3 elements)
    assert get_max_triples(1) == 0

def test_n_2():
    # Length 2: still fewer than 3 elements
    assert get_max_triples(2) == 0

def test_n_3():
    # Length 3: exactly one triple possible
    # a = [1, 3, 7] for i=1,2,3 -> a = [1, 3, 7]
    # Sum = 1 + 3 + 7 = 11 (not a multiple of 3)
    assert get_max_triples(3) == 0

def test_n_4():
    # a = [1, 3, 7, 13]
    # Triples:
    # (1, 3, 7) -> 11
    # (1, 3, 13) -> 17
    # (1, 7, 13) -> 21 (multiple of 3)
    # (3, 7, 13) -> 23
    # Total = 1
    assert get_max_triples(4) == 1

def test_n_5_example():
    # Example from docstring
    # a = [1, 3, 7, 13, 21]
    # Only (1, 7, 13) sums to 21 (multiple of 3)
    assert get_max_triples(5) == 1

def test_n_6():
    # n = 6
    # a = [1, 3, 7, 13, 21, 31]
    # Let's check remainders modulo 3 for a[i] = i^2 - i + 1:
    # i=1: 1 (mod 3) -> 1
    # i=2: 3 -> 0
    # i=3: 7 -> 1
    # i=4: 13 -> 1
    # i=5: 21 -> 0
    # i=6: 31 -> 1
    # Remainders array mod 3: [1, 0, 1, 1, 0, 1]
    # We want sum of 3 indices to be 0 mod 3.
    # Possible combinations of 3 remainders summing to 0 mod 3:
    # - (0, 0, x) -> none available since count of 0s is 2.
    # - (1, 1, 1) -> 4 ones available (at indices 0, 2, 3, 5). Number of ways = 4 choose 3 = 4.
    # Let's verify with the function.
    assert get_max_triples(6) == 4
