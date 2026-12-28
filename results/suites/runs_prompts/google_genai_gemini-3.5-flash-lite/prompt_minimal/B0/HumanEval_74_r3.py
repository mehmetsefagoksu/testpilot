from solution import total_match


def test_total_match_both_empty():
    assert total_match([], []) == []


def test_total_match_second_list_smaller():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 = 4
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_total_match_first_list_smaller():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 + 5 + 7 = 16
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_total_match_second_list_smaller_2():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 + 2 = 6
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_total_match_first_list_smaller_single_chars():
    # lst1 total chars: 1
    # lst2 total chars: 5
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_total_match_equal_length_returns_first():
    # lst1 total chars: 3 ('abc')
    # lst2 total chars: 3 ('xyz')
    # Should return the first list when equal
    assert total_match(['abc'], ['xyz']) == ['abc']


def test_total_match_empty_and_non_empty():
    # lst1 total chars: 0
    # lst2 total chars: 3 ('abc')
    assert total_match([], ['abc']) == []
    # lst1 total chars: 3 ('abc')
    # lst2 total chars: 0
    assert total_match(['abc'], []) == []
