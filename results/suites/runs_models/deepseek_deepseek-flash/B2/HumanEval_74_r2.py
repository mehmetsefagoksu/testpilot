from solution import *


def test_both_empty():
    assert total_match([], []) == []


def test_first_empty_second_nonempty():
    assert total_match([], ['a']) == []


def test_first_nonempty_second_empty():
    # ['a'] has 1 char, [] has 0 chars -> the shorter-total list (second) wins
    assert total_match(['a'], []) == []


def test_example_one():
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_example_two():
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_example_three():
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_example_four():
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_tie_returns_first_list():
    assert total_match(['ab'], ['cd']) == ['ab']


def test_tie_different_lengths_returns_first():
    assert total_match(['a', 'b'], ['ab']) == ['a', 'b']


def test_tie_empty_strings():
    assert total_match(['', ''], ['']) == ['', '']


def test_second_smaller_returns_second():
    assert total_match(['aaa'], ['a']) == ['a']


def test_first_smaller_returns_first():
    assert total_match(['a'], ['aaa']) == ['a']


def test_empty_strings_only_first():
    assert total_match([''], ['a']) == ['']


def test_empty_strings_only_second():
    assert total_match(['a'], ['']) == ['']


def test_many_empty_strings_first_smaller():
    assert total_match(['', '', ''], ['x']) == ['', '', '']


def test_identity_of_returned_list_first():
    lst1 = ['a', 'b']
    lst2 = ['c', 'd']
    result = total_match(lst1, lst2)
    assert result is lst1


def test_identity_of_returned_list_second():
    lst1 = ['abc']
    lst2 = ['d']
    result = total_match(lst1, lst2)
    assert result is lst2


def test_long_strings_comparison():
    assert total_match(['x' * 100], ['y' * 99]) == ['y' * 99]


def test_long_strings_first_smaller():
    assert total_match(['x' * 99], ['y' * 100]) == ['x' * 99]


def test_equal_totals_multi_item():
    # totals 4 vs 3 -> second list has fewer chars
    assert total_match(['aa', 'bb'], ['a', 'b', 'c']) == ['a', 'b', 'c']


def test_equal_totals_multi_item_tie():
    # totals 4 vs 4 -> first list wins on tie
    assert total_match(['aa', 'bb'], ['a', 'b', 'cc']) == ['aa', 'bb']


def test_single_empty_string_both():
    assert total_match([''], ['']) == ['']


def test_lists_with_digits():
    assert total_match(['1', '2'], ['3', '4', '5']) == ['1', '2']


def test_boundary_off_by_one():
    assert total_match(['abc'], ['ab']) == ['ab']
    assert total_match(['ab'], ['abc']) == ['ab']
