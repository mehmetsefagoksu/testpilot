from solution import total_match

def test_examples():
    assert total_match([], []) == []
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_same_total_chars_returns_first():
    # lst1 total chars == lst2 total chars -> returns lst1
    assert total_match(['abc'], ['xyz']) == ['abc']
    assert total_match(['a', 'b'], ['ab']) == ['a', 'b']

def test_lst2_smaller():
    assert total_match(['hello'], ['hi']) == ['hi']

def test_empty_lists():
    assert total_match([], ['a']) == []
    assert total_match(['a'], []) == []
