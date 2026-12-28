from solution import get_max_triples

def test_example():
    assert get_max_triples(5) == 1

def test_small_n():
    assert get_max_triples(1) == 0
    assert get_max_triples(2) == 0
    assert get_max_triples(3) == 0
    assert get_max_triples(4) == 1

def test_explicit_values():
    assert get_max_triples(1) == 0
    assert get_max_triples(2) == 0
    assert get_max_triples(3) == 0
    assert get_max_triples(4) == 1
    assert get_max_triples(5) == 1
    assert get_max_triples(6) == 4
    assert get_max_triples(7) == 10

def test_type_and_return():
    result = get_max_triples(5)
    assert isinstance(result, int)
    assert result == 1
