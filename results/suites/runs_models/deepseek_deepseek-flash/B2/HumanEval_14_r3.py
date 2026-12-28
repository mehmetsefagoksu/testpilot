from solution import *


def test_all_prefixes_abc():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_all_prefixes_single_char():
    assert all_prefixes('a') == ['a']


def test_all_prefixes_empty():
    assert all_prefixes('') == []


def test_all_prefixes_two_chars():
    assert all_prefixes('xy') == ['x', 'xy']


def test_all_prefixes_repeated_chars():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_all_prefixes_longer_string():
    assert all_prefixes('hello') == ['h', 'he', 'hel', 'hell', 'hello']


def test_all_prefixes_with_spaces_and_digits():
    assert all_prefixes('a1 b') == ['a', 'a1', 'a1 ', 'a1 b']


def test_all_prefixes_result_length():
    assert len(all_prefixes('abcdef')) == 6


def test_all_prefixes_returns_list():
    result = all_prefixes('ab')
    assert isinstance(result, list)
    assert result == ['a', 'ab']
