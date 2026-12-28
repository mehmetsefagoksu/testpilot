import pytest

from solution import *


def test_abc():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_single_char():
    assert all_prefixes('a') == ['a']


def test_empty_string():
    assert all_prefixes('') == []


def test_two_chars():
    assert all_prefixes('ab') == ['a', 'ab']


def test_repeated_chars():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_digits():
    assert all_prefixes('123') == ['1', '12', '123']


def test_spaces_and_punctuation():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']
    assert all_prefixes('!?') == ['!', '!?']


def test_newline_in_string():
    assert all_prefixes('a\nb') == ['a', 'a\n', 'a\nb']


def test_longer_word():
    assert all_prefixes('hello') == ['h', 'he', 'hel', 'hell', 'hello']


def test_unicode_characters():
    assert all_prefixes('αβ') == ['α', 'αβ']


def test_result_length_equals_input_length():
    s = 'abcdef'
    result = all_prefixes(s)
    assert len(result) == len(s)


def test_prefixes_are_increasing_in_length():
    result = all_prefixes('xyz')
    assert [len(p) for p in result] == [1, 2, 3]


def test_each_prefix_is_prefix_of_input():
    s = 'stack'
    result = all_prefixes(s)
    for prefix in result:
        assert s.startswith(prefix)


def test_returns_list_type():
    result = all_prefixes('ab')
    assert isinstance(result, list)
    assert all(isinstance(p, str) for p in result)


def test_repeated_calls_independent():
    assert all_prefixes('ab') == ['a', 'ab']
    assert all_prefixes('cd') == ['c', 'cd']
    assert all_prefixes('ab') == ['a', 'ab']


def test_empty_string_returns_new_list_each_call():
    first = all_prefixes('')
    second = all_prefixes('')
    assert first == []
    assert second == []
    assert first is not second
