from solution import total_match

def test_examples():
    assert total_match([], []) == []
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_equal_length_returns_first():
    # Both have 4 characters total ('abcd' vs 'wxyz')
    assert total_match(['abcd'], ['wxyz']) == ['abcd']
    # Empty lists have 0 characters total
    assert total_match([], ['']) == []
    assert total_match([''], []) == ['']

def test_lst1_strictly_less():
    assert total_match(['a'], ['ab']) == ['a']

def test_lst2_strictly_less():
    assert total_match(['ab'], ['a']) == ['a']

def test_empty_and_non_empty():
    assert total_match([], ['a']) == []
    assert total_match(['a'], []) == []

def test_multiple_strings():
    assert total_match(['abc', 'de'], ['a', 'b', 'c', 'd', 'e', 'f']) == ['abc', 'de']
