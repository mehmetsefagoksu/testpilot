from solution import total_match

def test_total_match_both_empty():
    assert total_match([], []) == []

def test_total_match_lst1_shorter():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 = 4
    # lst2 is strictly less, so return lst2
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']

def test_total_match_lst1_longer():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 + 5 + 7 = 16
    # lst1 is less, return lst1
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']

def test_total_match_lst2_longer_than_lst1():
    # lst1 total chars: 2 + 5 = 7
    # lst2 total chars: 2 + 2 + 2 = 6
    # lst2 is less, return lst2
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']

def test_total_match_single_elements():
    # lst1 total chars: 1 ('4') -> 1
    # lst2 total chars: 1+1+1+1+1 ('1','2','3','4','5') -> 5
    # lst1 is less, return lst1
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_total_match_equal_length_chars_returns_first():
    # lst1 total chars: 3 ('abc') -> 3
    # lst2 total chars: 3 ('xyz') -> 3
    # Equal lengths should return lst1 (testing the <= boundary condition)
    assert total_match(['abc'], ['xyz']) == ['abc']

def test_total_match_empty_lst1_vs_non_empty_lst2():
    # lst1 total chars: 0
    # lst2 total chars: 2 ('hi')
    # lst1 <= lst2, return lst1
    assert total_match([], ['hi']) == []

def test_total_match_non_empty_lst1_vs_empty_lst2():
    # lst1 total chars: 2 ('hi')
    # lst2 total chars: 0
    # lst1 (2) <= lst2 (0) is False, return lst2
    assert total_match(['hi'], []) == []

def test_total_match_empty_strings_in_list():
    # Tests that empty strings contribute 0 to the sum
    # lst1 total chars: 0 + 0 = 0
    # lst2 total chars: 1 ('a') = 1
    assert total_match(['', ''], ['a']) == ['', '']
