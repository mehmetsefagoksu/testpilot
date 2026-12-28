from solution import *


def test_all_prefixes_basic():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_all_prefixes_single_char():
    assert all_prefixes('a') == ['a']


def test_all_prefixes_empty_string():
    assert all_prefixes('') == []


def test_all_prefixes_repeated_chars():
    assert all_prefixes('aa') == ['a', 'aa']


def test_all_prefixes_with_spaces():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_all_prefixes_with_numbers():
    assert all_prefixes('123') == ['1', '12', '123']


def test_all_prefixes_longer_string():
    assert all_prefixes('hello') == ['h', 'he', 'hel', 'hell', 'hello']


def test_all_prefixes_leading_whitespace():
    assert all_prefixes(' abc') == [' ', ' a', ' ab', ' abc']


def test_all_prefixes_length_matches_input():
    string = 'prefixes'
    result = all_prefixes(string)
    assert len(result) == len(string)


def test_all_prefixes_last_element_is_full_string():
    string = 'testing'
    result = all_prefixes(string)
    assert result[-1] == string
