from solution import total_match

def test_examples():
    assert total_match([], []) == []
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_equal_length():
    # If the two lists have the same number of chars, return the first list.
    assert total_match(['abc'], ['xyz']) == ['abc']
    assert total_match(['a', 'b'], ['ab']) == ['a', 'b']

def test_first_shorter():
    assert total_match(['a'], ['ab']) == ['a']

def test_second_shorter():
    assert total_match(['ab'], ['a']) == ['a']

def test_empty_lists_combinations():
    assert total_match([], ['a']) == []
    assert total_match(['a'], []) == []

def test_different_string_lengths():
    assert total_match(['abcdef'], ['abc']) == ['abc']
    assert total_match(['abc'], ['abcdef']) == ['abc']
