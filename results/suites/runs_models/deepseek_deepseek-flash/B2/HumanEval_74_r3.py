from solution import *


def test_both_empty():
    assert total_match([], []) == []


def test_first_empty_second_not():
    assert total_match([], ['a']) == []


def test_second_empty_first_not():
    assert total_match(['a'], []) == []


def test_docstring_example_one():
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_docstring_example_two():
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_docstring_example_three():
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_docstring_example_four():
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_first_less_returns_first():
    assert total_match(['a'], ['ab']) == ['a']


def test_second_less_returns_second():
    assert total_match(['ab'], ['a']) == ['a']


def test_tie_returns_first():
    assert total_match(['ab'], ['cd']) == ['ab']
    assert total_match(['a', 'b'], ['ab']) == ['a', 'b']


def test_empty_strings_count_zero():
    assert total_match(['', ''], ['']) == ['', '']


def test_empty_strings_vs_nonempty():
    assert total_match(['', ''], ['a']) == ['', '']


def test_same_object_returned_on_tie():
    lst1 = ['ab']
    lst2 = ['cd']
    result = total_match(lst1, lst2)
    assert result is lst1


def test_returns_second_object_when_second_shorter():
    lst1 = ['abcdef']
    lst2 = ['ab']
    result = total_match(lst1, lst2)
    assert result is lst2


def test_many_strings():
    assert total_match(['a', 'b', 'c'], ['aa', 'bb', 'cc']) == ['a', 'b', 'c']
    assert total_match(['aa', 'bb', 'cc'], ['a', 'b', 'c']) == ['a', 'b', 'c']
