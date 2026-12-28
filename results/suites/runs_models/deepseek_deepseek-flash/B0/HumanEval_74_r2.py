from solution import *


def test_both_empty():
    assert total_match([], []) == []


def test_first_empty_second_nonempty():
    assert total_match([], ['a']) == []
    assert total_match([], ['abc', 'def']) == []


def test_second_empty_first_nonempty():
    assert total_match(['a'], []) == []
    assert total_match(['abc', 'def'], []) == []


def test_docstring_examples():
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_equal_totals_returns_first_list():
    assert total_match(['ab'], ['cd']) == ['ab']
    assert total_match(['a', 'b'], ['ab']) == ['a', 'b']
    assert total_match(['x', 'y', 'z'], ['abc']) == ['x', 'y', 'z']
    assert total_match(['abc', 'def'], ['abcdef']) == ['abc', 'def']


def test_first_has_less_total_chars():
    assert total_match(['a'], ['ab']) == ['a']
    assert total_match(['a', 'b'], ['abc', 'def']) == ['a', 'b']
    assert total_match(['1'], ['1', '2', '3', '4']) == ['1']


def test_second_has_less_total_chars():
    assert total_match(['ab'], ['a']) == ['a']
    assert total_match(['abc', 'def'], ['a', 'b']) == ['a', 'b']
    assert total_match(['hello'], ['hi']) == ['hi']


def test_empty_strings_count_as_zero_length():
    assert total_match(['', ''], ['']) == ['', '']
    assert total_match(['', ''], ['a']) == ['', '']
    assert total_match(['a'], ['', '']) == ['a']
    assert total_match([''], ['']) == ['']


def test_single_element_lists():
    assert total_match(['a'], ['b']) == ['a']
    assert total_match(['ab'], ['b']) == ['b']
    assert total_match(['a'], ['bc']) == ['a']


def test_returns_original_list_objects():
    lst1 = ['a', 'b']
    lst2 = ['abc']
    assert total_match(lst1, lst2) is lst1

    lst3 = ['abc']
    lst4 = ['a', 'b']
    assert total_match(lst3, lst4) is lst4
