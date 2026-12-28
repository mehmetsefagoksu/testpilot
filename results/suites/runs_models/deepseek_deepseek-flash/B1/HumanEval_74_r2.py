from solution import *


def test_both_empty():
    assert total_match([], []) == []


def test_first_empty_second_nonempty():
    assert total_match([], ['a']) == []


def test_second_empty_first_nonempty():
    assert total_match(['a'], []) == []


def test_example_second_shorter():
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_example_first_shorter():
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_example_tie_returns_first():
    # ['hi','admin'] -> 7 chars, ['hI','hi','hi'] -> 6 chars => second
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_example_single_element_shorter():
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_tie_returns_first_list_object():
    a = ['ab', 'cde']
    b = ['x', 'yz']
    # a: 2+3 = 5 ; b: 1+2 = 3 -> second shorter
    assert total_match(a, b) is b
    c = ['a', 'bcde']
    # c: 1+4 = 5 ; d: 2+3 = 5 -> tie, first returned
    d = ['ab', 'cde']
    assert total_match(c, d) is c


def test_tie_with_empty_strings():
    a = ['', '']
    b = ['', '', '']
    assert total_match(a, b) is a


def test_second_list_returned_identical_object():
    a = ['abc']
    b = ['ab']
    assert total_match(a, b) is b


def test_empty_strings_count_as_zero():
    a = ['', '']
    b = ['a']
    assert total_match(a, b) is a
    assert total_match(b, a) is a


def test_many_short_vs_one_long():
    a = ['a', 'b', 'c']
    b = ['abcdef']
    assert total_match(a, b) == ['a', 'b', 'c']
    assert total_match(b, a) == ['a', 'b', 'c']


def test_lists_with_long_strings():
    a = ['hello world']
    b = ['hi', 'there']
    assert total_match(a, b) == ['hi', 'there']


def test_duplicate_contents():
    a = ['ab', 'ab']
    b = ['abc']
    # a: 4 chars ; b: 3 chars -> second
    assert total_match(a, b) == ['abc']
    assert total_match(b, a) == ['abc']


def test_single_equal_length_strings_tie():
    a = ['xyz']
    b = ['abc']
    assert total_match(a, b) is a


def test_ordering_preserved():
    a = ['ccc', 'dd', 'e']
    b = ['aaa', 'bb', 'cc']
    # a: 3+2+1 = 6 ; b: 3+2+2 = 7
    assert total_match(a, b) == ['ccc', 'dd', 'e']
    assert total_match(b, a) == ['ccc', 'dd', 'e']


def test_one_empty_list_and_other_all_empty_strings():
    a = []
    b = ['', '']
    assert total_match(a, b) is a
    assert total_match(b, a) is b


def test_returns_empty_list_when_both_empty():
    a = []
    b = []
    assert total_match(a, b) is a
