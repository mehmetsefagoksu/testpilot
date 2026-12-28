from solution import get_max_triples

def test_get_max_triples_n_1():
    # n = 1: length of a is 1, not enough elements for a triple (i < j < k requires n >= 3)
    assert get_max_triples(1) == 0

def test_get_max_triples_n_2():
    # n = 2: length of a is 2, still not enough elements for a triple
    assert get_max_triples(2) == 0

def test_get_max_triples_n_3():
    # n = 3: a = [1, 3, 7]
    # Sums: 1 + 3 + 7 = 11 (not multiple of 3)
    # Expected output: 0
    assert get_max_triples(3) == 0

def test_get_max_triples_n_4():
    # n = 4: a = [1, 3, 7, 13]
    # Triples:
    # (1, 3, 7) -> 11
    # (1, 3, 13) -> 17
    # (1, 7, 13) -> 21 (multiple of 3)
    # (3, 7, 13) -> 23
    # Expected output: 1
    assert get_max_triples(4) == 1

def test_get_max_triples_n_5():
    # Example from docstring: n = 5, a = [1, 3, 7, 13, 21]
    # Expected output: 1
    assert get_max_triples(5) == 1

def test_get_max_triples_n_6():
    # n = 6: a = [1, 3, 7, 13, 21, 31]
    # Let's check combinations or just verify against expected behavior for n=6
    # a mod 3 sequence for i=1..6:
    # i=1: 1
    # i=2: 3 -> 0
    # i=3: 7 -> 1
    # i=4: 13 -> 1
    # i=5: 21 -> 0
    # i=6: 31 -> 1
    # Modulo pattern: [1, 0, 1, 1, 0, 1]
    # Triples summing to 0 mod 3 can be formed by:
    # - Three elements with mod 0: count(0) choose 3 -> 2 choose 3 = 0
    # - Three elements with mod 1: count(1) choose 3 -> 4 choose 3 = 4
    # - One of each (0, 1, 1) -> count(0) * (count(1) choose 2) = 2 * 6 = 12
    # Total = 0 + 4 + 12 = 16
    assert get_max_triples(6) == 16
