from solution import total_match

def test_total_match_empty_lists():
    assert total_match([], []) == []

def test_total_match_second_smaller():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 = 4
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']

def test_total_match_first_smaller():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 + 5 + 7 = 16
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']

def test_total_match_second_smaller_another():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 + 2 = 6
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']

def test_total_match_single_elements():
    # lst1 total chars: 1 ('4')
    # lst2 total chars: 5 (1, 2, 3, 4, 5)
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_total_match_equal_length_returns_first():
    # lst1 total chars: 3 ('abc')
    # lst2 total chars: 3 ('xyz')
    assert total_match(['abc'], ['xyz']) == ['abc']

def test_total_match_empty_list_vs_non_empty():
    # lst1 total chars: 0
    # lst2 total chars: 3
    assert total_match([], ['abc']) == []

def test_total_match_non_empty_vs_empty():
    # lst1 total chars: 3
    # lst2 total chars: 0
    assert total_match(['abc'], []) == []
