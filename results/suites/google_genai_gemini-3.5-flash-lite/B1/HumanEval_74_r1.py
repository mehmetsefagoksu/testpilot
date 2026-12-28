from solution import total_match

def test_examples():
    assert total_match([], []) == []
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_equal_lengths_returns_first():
    assert total_match(['abc'], ['xyz']) == ['abc']
    assert total_match(['a', 'b'], ['ab']) == ['a', 'b']

def test_lst2_smaller():
    assert total_match(['abcd', 'e'], ['xyz']) == ['xyz']
