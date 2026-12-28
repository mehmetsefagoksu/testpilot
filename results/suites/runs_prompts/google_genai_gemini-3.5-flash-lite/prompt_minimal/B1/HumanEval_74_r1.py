import pytest
from solution import total_match

def test_examples():
    assert total_match([], []) == []
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_equal_length_returns_first():
    # lst1 total chars = 4 ('ab', 'cd')
    # lst2 total chars = 4 ('ef', 'gh')
    # Should return lst1 because l1 <= l2 (0 or equal)
    assert total_match(['ab', 'cd'], ['ef', 'gh']) == ['ab', 'cd']

def test_first_list_shorter():
    assert total_match(['a'], ['bb', 'cc']) == ['a']

def test_second_list_shorter():
    assert total_match(['abc', 'def'], ['z']) == ['z']
