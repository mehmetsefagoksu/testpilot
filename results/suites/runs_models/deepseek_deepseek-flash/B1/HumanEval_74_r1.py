from solution import *


def test_both_empty():
    assert total_match([], []) == []


def test_example_one():
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_example_two():
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_example_three():
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_example_four():
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_first_list_smaller_is_returned():
    assert total_match(['a'], ['aa']) == ['a']


def test_second_list_smaller_is_returned():
    assert total_match(['aa'], ['a']) == ['a']


def test_equal_total_returns_first_list():
    lst1 = ['ab', 'c']
    lst2 = ['a', 'bc']
    result = total_match(lst1, lst2)
    assert result == lst1
    assert result is lst1


def test_first_list_returned_by_identity():
    lst1 = ['a']
    lst2 = ['a', 'b']
    result = total_match(lst1, lst2)
    assert result is lst1


def test_second_list_returned_by_identity():
    lst1 = ['a', 'b']
    lst2 = ['a']
    result = total_match(lst1, lst2)
    assert result is lst2


def test_empty_first_list_returns_first():
    assert total_match([], ['a']) == []


def test_empty_second_list_returns_second():
    assert total_match(['a'], []) == []


def test_both_empty_identity():
    lst1 = []
    lst2 = []
    result = total_match(lst1, lst2)
    assert result is lst1


def test_empty_strings_count_zero():
    # both lists total zero characters -> first list returned
    assert total_match([''], ['', '']) == ['']


def test_counts_characters_not_strings():
    # lst1 has 3 chars in 1 string, lst2 has 4 chars in 4 strings
    assert total_match(['abc'], ['a', 'b', 'c', 'd']) == ['abc']


def test_long_strings():
    lst1 = ['a' * 100]
    lst2 = ['a' * 50, 'b' * 49]
    assert total_match(lst1, lst2) == lst2


def test_single_empty_string_vs_empty_list():
    # both total 0 chars -> first list returned
    assert total_match([''], []) == ['']


def test_empty_list_vs_single_empty_string():
    # both total 0 chars -> first list returned
    assert total_match([], ['']) == []


def test_duplicate_strings():
    assert total_match(['ab', 'ab'], ['a', 'b', 'c']) == ['a', 'b', 'c']


def test_unicode_strings():
    assert total_match(['héllo'], ['hi']) == ['hi']


def test_result_equality_for_multiple_cases():
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']
