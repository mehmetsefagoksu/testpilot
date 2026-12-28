from solution import total_match

def test_total_match_examples():
    assert total_match([], []) == []
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_total_match_same_length_returns_first():
    assert total_match(['abc'], ['def']) == ['abc']
    assert total_match(['a', 'b'], ['c', 'd']) == ['a', 'b']

def test_total_match_second_list_shorter():
    assert total_match(['abc', 'def'], ['ab']) == ['ab']

def test_total_match_empty_and_non_empty():
    assert total_match([], ['a']) == []
    assert total_match(['a'], []) == []
