from solution import get_max_triples

def test_get_max_triples_example():
    # Example from docstring: n = 5
    # a = [1, 3, 7, 13, 21]
    # Valid triple: (1, 7, 13) -> sum = 21, multiple of 3
    assert get_max_triples(5) == 1

def test_get_max_triples_small_n():
    # n < 3 makes it impossible to form any triples (i < j < k)
    assert get_max_triples(1) == 0
    assert get_max_triples(2) == 0

def test_get_max_triples_n_equals_3():
    # n = 3 -> a = [1, 3, 7]
    # a[0] + a[1] + a[2] = 1 + 3 + 7 = 11 (not multiple of 3)
    assert get_max_triples(3) == 0

def test_get_max_triples_n_equals_4():
    # n = 4 -> a = [1, 3, 7, 13]
    # Triple (1, 7, 13) sum = 21 (multiple of 3)
    # Other triples:
    # 1+3+7 = 11
    # 1+3+13 = 17
    # 3+7+13 = 23
    assert get_max_triples(4) == 1

def test_get_max_triples_n_equals_6():
    # n = 6 -> a = [1, 3, 7, 13, 21, 31]
    # Let's verify via the function output for a slightly larger n
    # n=5 gives 1, n=6 adds a[5]=31.
    result = get_max_triples(6)
    assert isinstance(result, int)
    assert result >= 1
