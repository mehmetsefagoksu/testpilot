from solution import total_match

def test_examples():
    assert total_match([], []) == []
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_same_length_chars():
    # If two lists have the same number of chars, return the first list.
    assert total_match(['abc'], ['xyz']) == ['abc']
    assert total_match(['a', 'b'], ['ab']) == ['a', 'b']

def test_lst1_strictly_less():
    assert total_match(['a'], ['ab']) == ['a']

def test_lst2_strictly_less():
    assert total_match(['ab'], ['a']) == ['a']

def test_empty_lists():
    assert total_match([], ['a']) == []
    assert total_match(['a'], []) == []

def test_multiple_strings_and_lengths():
    assert total_match(['hello', 'world'], ['python']) == ['python']
    assert total_match(['python'], ['hello', 'world']) == ['python']
