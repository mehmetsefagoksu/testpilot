from solution import total_match

def test_total_match_both_empty():
    assert total_match([], []) == []

def test_total_match_first_strictly_less():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 + 5 + 7 = 16
    # 7 < 16, so lst1 is returned
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']

def test_total_match_second_strictly_less():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 = 4
    # 4 < 7, so lst2 is returned
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']

def test_total_match_equal_returns_first():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 + 3 = 7
    # Equal, so lst1 (the first list) is returned per docstring rule ("if the two lists have the same number of chars, return the first list")
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hi', 'admin']

def test_total_match_single_elements():
    # lst1 total chars: 1 ('4') -> 1
    # lst2 total chars: 5 * 1 = 5
    # 1 < 5, so lst1 is returned
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_total_match_empty_vs_non_empty():
    # Empty list has 0 chars, non-empty has chars > 0
    assert total_match([], ['a']) == []
    assert total_match(['a'], []) == []

def test_total_match_tie_exact_same_content():
    # Equal total chars and identical lists, should return the first one
    assert total_match(['abc', 'de'], ['ab', 'cde']) == ['abc', 'de']
