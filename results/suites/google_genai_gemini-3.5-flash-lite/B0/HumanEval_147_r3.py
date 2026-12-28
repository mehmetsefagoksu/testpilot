from solution import get_max_triples

def test_get_max_triples_n5():
    # Example from docstring: n = 5
    # a = [1, 3, 7, 13, 21]
    # Valid triple: (1, 7, 13) -> 1 + 7 + 13 = 21 (multiple of 3)
    assert get_max_triples(5) == 1

def test_get_max_triples_too_small():
    # n < 3 cannot form any triples (i < j < k requires at least 3 elements)
    assert get_max_triples(1) == 0
    assert get_max_triples(2) == 0

def test_get_max_triples_n3():
    # n = 3 -> a = [1, 3, 7]
    # Triples: (1, 3, 7) -> 1 + 3 + 7 = 11 (not multiple of 3)
    assert get_max_triples(3) == 0

def test_get_max_triples_n4():
    # n = 4 -> a = [1, 3, 7, 13]
    # Possible triples:
    # (1, 3, 7) -> 11
    # (1, 3, 13) -> 17
    # (1, 7, 13) -> 21 (divisible by 3)
    # (3, 7, 13) -> 23
    assert get_max_triples(4) == 1

def test_get_max_triples_n6():
    # n = 6 -> a = [1, 3, 7, 13, 21, 31]
    # Let's check correctness for n=6
    # A = [1, 3, 7, 13, 21, 31]
    # Residues mod 3:
    # 1 -> 1
    # 3 -> 0
    # 7 -> 1
    # 13 -> 1
    # 21 -> 0
    # 31 -> 1
    # Counts of residues mod 3:
    # 0: indices corresponding to 3 and 21 (count = 2)
    # 1: indices corresponding to 1, 7, 13, 31 (count = 4)
    # 2: count = 0
    # Sum of 3 elements is divisible by 3 if:
    # - all three have residue 0: C(2, 3) = 0
    # - all three have residue 1: C(4, 3) = 4
    # - all three have residue 2: C(0, 3) = 0
    # - one of each (0, 1, 2): 2 * 4 * 0 = 0
    # Total expected = 4
    assert get_max_triples(6) == 4
