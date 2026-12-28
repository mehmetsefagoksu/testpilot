from solution import *


def test_empty_both():
    assert total_match([], []) == []


def test_both_empty_returns_first_identity():
    a, b = [], []
    assert total_match(a, b) is a


def test_first_longer_returns_second():
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_second_longer_returns_first():
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_docstring_example4():
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_docstring_example5():
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_equal_char_counts_returns_first_list():
    a = ['ab', 'cd']
    b = ['abcd']
    assert total_match(a, b) is a


def test_first_empty_second_nonempty():
    a = []
    b = ['abc']
    assert total_match(a, b) is a


def test_first_nonempty_second_empty():
    a = ['abc']
    b = []
    assert total_match(a, b) is b


def test_empty_strings_do_not_count():
    a = ['', '']
    b = ['']
    assert total_match(a, b) is a


def test_both_empty_strings_equal():
    a = ['']
    b = ['']
    assert total_match(a, b) is a


def test_single_vs_many_equal_sums():
    a = ['ab']
    b = ['a', 'b']
    assert total_match(a, b) is a


def test_off_by_one_smaller_second():
    a = ['abc']
    b = ['ab']
    assert total_match(a, b) is b


def test_off_by_one_smaller_first():
    a = ['ab']
    b = ['abc']
    assert total_match(a, b) is a


def test_case_sensitivity_not_affecting_lengths():
    a = ['ABC', 'd']
    b = ['abcd']
    assert total_match(a, b) is a


def test_digits_count_as_chars():
    a = ['12345']
    b = ['1', '2', '3', '4']
    assert total_match(a, b) is b


def test_whitespace_counted_in_lengths():
    a = [' ']
    b = ['']
    assert total_match(a, b) is b


def test_longer_list_with_fewer_chars_returned():
    a = ['abcdefghij']
    b = ['a', 'b', 'c', 'd', 'e']
    assert total_match(a, b) is b


def test_returns_reference_to_input_list():
    a = ['x', 'y']
    b = ['zzzz']
    assert total_match(a, b) is a
    assert total_match(b, a) is a
