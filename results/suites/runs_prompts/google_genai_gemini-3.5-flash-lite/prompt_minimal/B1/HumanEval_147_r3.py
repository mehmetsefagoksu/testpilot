from solution import get_max_triples

def test_example():
    assert get_max_triples(5) == 1

def test_small_n():
    assert get_max_triples(1) == 0
    assert get_max_triples(2) == 0
    assert get_max_triples(3) == 0
    assert get_max_triples(4) == 1

def test_larger_n():
    assert get_max_triples(6) > 0
    assert isinstance(get_max_triples(6), int)
