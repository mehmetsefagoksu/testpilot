from solution import get_max_triples

def test_example():
    assert get_max_triples(5) == 1

def test_small_n():
    assert get_max_triples(1) == 0
    assert get_max_triples(2) == 0
    assert get_max_triples(3) == 0
    assert get_max_triples(4) == 1

def test_n_6():
    # Verify with explicit computation or return type / expected values for n=6, 7 etc.
    res = get_max_triples(6)
    assert isinstance(res, int)
    assert res >= 0

def test_larger_n():
    assert get_max_triples(7) >= 0
    assert get_max_triples(10) >= 0
