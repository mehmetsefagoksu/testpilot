from solution import *

def test_get_max_triples_n_1():
    # n = 1: Array has length 1, no triples can be formed (i < j < k requires at least 3 elements)
    assert get_max_triples(1) == 0

def test_get_max_triples_n_2():
    # n = 2: Array has length 2, still not enough elements for a triple
    assert get_max_triples(2) == 0

def test_get_max_triples_n_3():
    # n = 3: Exactly 3 elements, one triple possible (indices 0, 1, 2)
    # A = [1, 3, 7] -> sum = 11 (not div by 3) -> 0 triples
    assert get_max_triples(3) == 0

def test_get_max_triples_n_4():
    # n = 4: A = [1, 3, 7, 13]
    # Triples:
    # (1, 3, 7) -> 11
    # (1, 3, 13) -> 17
    # (1, 7, 13) -> 21 (div by 3)
    # (3, 7, 13) -> 23
    # Total = 1
    assert get_max_triples(4) == 1

def test_get_max_triples_n_5():
    # n = 5: Example from docstring
    # A = [1, 3, 7, 13, 21]
    # Triples summing to multiple of 3: (1, 7, 13) -> 21
    assert get_max_triples(5) == 1

def test_get_max_triples_n_6():
    # n = 6: A = [1, 3, 7, 13, 21, 31]
    # Let's verify what n=6 produces.
    # A mod 3 pattern:
    # i=1: 1*1 - 1 + 1 = 1 (mod 3 -> 1)
    # i=2: 4 - 2 + 1 = 3 (mod 3 -> 0)
    # i=3: 9 - 3 + 1 = 7 (mod 3 -> 1)
    # i=4: 16 - 4 + 1 = 13 (mod 3 -> 1)
    # i=5: 25 - 5 + 1 = 21 (mod 3 -> 0)
    # i=6: 36 - 6 + 1 = 31 (mod 3 -> 1)
    # A_mod3 = [1, 0, 1, 1, 0, 1]
    # Combinations of 3 elements whose sum is 0 mod 3:
    # (0, 0, 0) -> none (only two zeros at indices 1 and 4)
    # (1, 1, 1) -> 4 ones available (indices 0, 2, 3, 5). 4 choose 3 = 4 ways.
    # Total should be 4.
    assert get_max_triples(6) == 4
