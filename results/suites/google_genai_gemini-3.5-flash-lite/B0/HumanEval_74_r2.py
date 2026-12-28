from solution import total_match

def test_total_match_empty():
    assert total_match([], []) == []

def test_total_match_second_smaller():
    # len(['hi', 'admin']) = 2 + 5 = 7
    # len(['hI', 'Hi']) = 2 + 2 = 4
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']

def test_total_match_first_smaller():
    # len(['hi', 'admin']) = 2 + 5 = 7
    # len(['hi', 'hi', 'admin', 'project']) = 2 + 2 + 5 + 7 = 16
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']

def test_total_match_second_smaller_another():
    # len(['hi', 'admin']) = 7
    # len(['hI', 'hi', 'hi']) = 2 + 2 + 2 = 6
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']

def test_total_match_first_smaller_single_char():
    # len(['4']) = 1
    # len(['1', '2', '3', '4', '5']) = 5
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_total_match_equal_lengths_returns_first():
    # len(['a', 'b']) = 2
    # len(['cd']) = 2
    # Since l1 <= l2, it should return lst1
    assert total_match(['a', 'b'], ['cd']) == ['a', 'b']

def test_total_match_empty_vs_non_empty():
    # len([]) = 0
    # len(['a']) = 1
    assert total_match([], ['a']) == []
    assert total_match(['a'], []) == []

def test_total_match_empty_strings_in_list():
    # len(['', 'abc']) = 3
    # len(['ab', 'c']) = 3
    # Equal lengths, should return the first list
    assert total_match(['', 'abc'], ['ab', 'c']) == ['', 'abc']
