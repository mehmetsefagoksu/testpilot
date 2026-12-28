from solution import *


def test_docstring_example():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_empty_string():
    assert all_prefixes('') == []


def test_single_char():
    assert all_prefixes('a') == ['a']


def test_two_chars():
    assert all_prefixes('ab') == ['a', 'ab']


def test_longer_string():
    assert all_prefixes('hello') == ['h', 'he', 'hel', 'hell', 'hello']


def test_result_length_matches_input_length():
    s = 'abcdefg'
    assert len(all_prefixes(s)) == len(s)


def test_last_prefix_is_full_string():
    s = 'xyz'
    assert all_prefixes(s)[-1] == s


def test_with_spaces_and_digits():
    assert all_prefixes('a1 b') == ['a', 'a1', 'a1 ', 'a1 b']


def test_repeated_characters():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_returns_new_list():
    result = all_prefixes('')
    assert result == []
    result.append('x')
    assert all_prefixes('') == []
