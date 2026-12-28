import pytest
from solution import total_match

def test_total_match_empty_lists():
    assert total_match([], []) == []

def test_total_match_second_list_smaller():
    # lst1: 'hi'(2) + 'admin'(5) = 7 chars
    # lst2: 'hI'(2) + 'Hi'(2) = 4 chars
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']

def test_total_match_first_list_smaller():
    # lst1: 'hi'(2) + 'admin'(5) = 7 chars
    # lst2: 'hi'(2) + 'hi'(2) + 'admin'(5) + 'project'(7) = 16 chars
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']

def test_total_match_second_list_smaller_alt():
    # lst1: 'hi'(2) + 'admin'(5) = 7 chars
    # lst2: 'hI'(2) + 'hi'(2) + 'hi'(2) = 6 chars
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']

def test_total_match_single_chars():
    # lst1: '4'(1) = 1 char
    # lst2: '1','2','3','4','5' = 5 chars
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_total_match_same_length_returns_first():
    # lst1: 'abc'(3)
    # lst2: 'xyz'(3)
    # Equal lengths should return the first list
    assert total_match(['abc'], ['xyz']) == ['abc']

def test_total_match_with_empty_strings():
    # lst1: ''(0) + 'a'(1) = 1 char
    # lst2: 'bb'(2) = 2 chars
    assert total_match(['', 'a'], ['bb']) == ['', 'a']
