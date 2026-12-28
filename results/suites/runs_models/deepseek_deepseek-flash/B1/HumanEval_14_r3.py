from solution import *


def test_all_prefixes_abc():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_all_prefixes_single_char():
    assert all_prefixes('a') == ['a']


def test_all_prefixes_empty_string():
    assert all_prefixes('') == []


def test_all_prefixes_two_chars():
    assert all_prefixes('xy') == ['x', 'xy']


def test_all_prefixes_longer_word():
    assert all_prefixes('hello') == ['h', 'he', 'hel', 'hell', 'hello']


def test_all_prefixes_repeated_chars():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_all_prefixes_with_spaces():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_all_prefixes_length_and_ordering():
    result = all_prefixes('abcd')
    assert len(result) == 4
    assert result == ['a', 'ab', 'abc', 'abcd']
    assert result == sorted(result, key=len)


def test_all_prefixes_does_not_return_empty_prefix():
    result = all_prefixes('z')
    assert '' not in result
    assert result[0] == 'z'


def test_all_prefixes_numeric_string():
    assert all_prefixes('123') == ['1', '12', '123']


def test_all_prefixes_returns_new_list_each_call():
    first = all_prefixes('ab')
    second = all_prefixes('ab')
    assert first == second
    assert first is not second
