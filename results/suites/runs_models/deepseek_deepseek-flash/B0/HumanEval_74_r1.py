import pytest
from solution import *


def test_both_empty():
    assert total_match([], []) == []


def test_doc_example_2():
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_doc_example_3():
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_doc_example_4():
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_doc_example_5():
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_tie_returns_first_list():
    assert total_match(['ab', 'c'], ['a', 'bc']) == ['ab', 'c']


def test_tie_returns_first_list_object_identity():
    lst1 = ['x', 'y']
    lst2 = ['z', 'w']
    assert total_match(lst1, lst2) is lst1


def test_tie_with_empty_strings():
    assert total_match([''], ['']) == ['']


def test_first_shorter():
    assert total_match(['a'], ['abc']) == ['a']


def test_second_shorter():
    assert total_match(['abc'], ['a']) == ['a']


def test_empty_strings_only_lists():
    assert total_match(['', ''], ['', '']) == ['', '']


def test_more_elements_but_fewer_chars():
    assert total_match(['a', 'b', 'c'], ['xx']) == ['a', 'b', 'c']


def test_returns_second_list_object_identity():
    lst1 = ['abcdef']
    lst2 = ['a']
    assert total_match(lst1, lst2) is lst2


def test_single_empty_string_vs_nonempty():
    assert total_match([''], ['a']) == ['']
    assert total_match(['a'], ['']) == ['']


def test_list_length_is_not_the_criterion():
    assert total_match(['longer'], ['a', 'b']) == ['a', 'b']


def test_lists_with_unicode_like_characters():
    assert total_match(['éé'], ['é']) == ['é']


def test_empty_first_list():
    assert total_match([], ['a']) == []
    assert total_match([], ['']) == []


def test_empty_second_list():
    assert total_match(['a'], []) == []
    assert total_match([''], []) == []
