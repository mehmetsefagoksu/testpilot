import pytest
from solution import all_prefixes


def test_all_prefixes_abc():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_all_prefixes_single_character():
    assert all_prefixes('a') == ['a']


def test_all_prefixes_empty_string():
    assert all_prefixes('') == []


def test_all_prefixes_longer_word():
    assert all_prefixes('hello') == ['h', 'he', 'hel', 'hell', 'hello']


def test_all_prefixes_repeated_characters():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_all_prefixes_with_spaces_and_symbols():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_all_prefixes_with_unicode():
    assert all_prefixes('éü') == ['é', 'éü']


def test_all_prefixes_result_length():
    s = 'abcdefghij'
    result = all_prefixes(s)
    assert len(result) == len(s)
    assert result[-1] == s
    assert result[0] == s[0]
