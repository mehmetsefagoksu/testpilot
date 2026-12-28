from solution import total_match

def test_total_match_both_empty():
    assert total_match([], []) == []

def test_total_match_first_smaller():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 = 4
    # Expected: lst2
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']

def test_total_match_second_smaller():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 + 5 + 7 = 16
    # Expected: lst1
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']

def test_total_match_equal_lengths_returns_first():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 + 3 = 7
    # Equal lengths, so should return lst1
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hi', 'admin']

def test_total_match_single_elements():
    # lst1 total chars: 1
    # lst2 total chars: 5
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_total_match_empty_lst1_non_empty_lst2():
    # lst1 total chars: 0
    # lst2 total chars: 3
    assert total_match([], ['a', 'b', 'c']) == []

def test_total_match_non_empty_lst1_empty_lst2():
    # lst1 total chars: 3
    # lst2 total chars: 0
    # Equal? No, l1 (3) > l2 (0), so returns lst2 (empty list)
    assert total_match(['a', 'b', 'c'], []) == []
