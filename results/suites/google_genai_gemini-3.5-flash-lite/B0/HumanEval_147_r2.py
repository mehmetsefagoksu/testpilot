from solution import get_max_triples

def test_get_max_triples_example():
    # Example from docstring: n = 5, a = [1, 3, 7, 13, 21], expected output = 1
    assert get_max_triples(5) == 1

def test_get_max_triples_small_n():
    # n < 3 makes it impossible to form a triple (i < j < k)
    assert get_max_triples(1) == 0
    assert get_max_triples(2) == 0

def test_get_max_triples_n_equals_3():
    # n = 3: a = [1, 3, 7]
    # Sum = 1 + 3 + 7 = 11 (not a multiple of 3)
    assert get_max_triples(3) == 0

def test_get_max_triples_n_equals_4():
    # n = 4: a = [1, 3, 7, 13]
    # Triples:
    # (1, 3, 7) -> 11
    # (1, 3, 13) -> 17
    # (1, 7, 13) -> 21 (multiple of 3)
    # (3, 7, 13) -> 23
    # Total = 1
    assert get_max_triples(4) == 1

def test_get_max_triples_n_equals_6():
    # Testing a slightly larger n to ensure loops cover more combinations
    # n = 6: a = [1, 3, 7, 13, 21, 31]
    # Let's verify it runs and returns a non-negative integer correctly.
    result = get_max_triples(6)
    assert isinstance(result, int)
    assert result >= 0
