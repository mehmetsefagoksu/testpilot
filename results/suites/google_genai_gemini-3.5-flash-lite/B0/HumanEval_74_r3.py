from solution import *

def test_total_match_both_empty():
    assert total_match([], []) == []

def test_total_match_second_smaller():
    # lst1: 'hi' (2) + 'admin' (5) = 7
    # lst2: 'hI' (2) + 'Hi' (2) = 4
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']

def test_total_match_first_smaller():
    # lst1: 'hi' (2) + 'admin' (5) = 7
    # lst2: 4 strings, total length = 2 + 2 + 5 + 7 = 16
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']

def test_total_match_second_smaller_another():
    # lst1: 7
    # lst2: 'hI' (2) + 'hi' (2) + 'hi' (2) = 6
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']

def test_total_match_single_elements():
    # lst1: '4' (1)
    # lst2: five '1' chars = 5
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_total_match_equal_lengths_returns_first():
    # lst1: 'abc' (3)
    # lst2: 'xyz' (3)
    # Equal total chars -> returns lst1
    assert total_match(['abc'], ['xyz']) == ['abc']

def test_total_match_empty_lst1_vs_non_empty_lst2():
    # lst1: 0
    # lst2: 'a' (1)
    assert total_match([], ['a']) == []

def test_total_match_non_empty_lst1_vs_empty_lst2():
    # lst1: 'a' (1)
    # lst2: 0
    assert total_match(['a'], []) == ['a']
