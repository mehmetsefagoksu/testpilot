from solution import *


def test_docstring_example():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_empty_string():
    assert all_prefixes('') == []


def test_single_character():
    assert all_prefixes('a') == ['a']


def test_two_characters():
    assert all_prefixes('ab') == ['a', 'ab']


def test_repeated_characters():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_longer_string():
    assert all_prefixes('abcd') == ['a', 'ab', 'abc', 'abcd']


def test_with_spaces():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_non_ascii():
    assert all_prefixes('éüñ') == ['é', 'éü', 'éüñ']


def test_length_of_result():
    result = all_prefixes('hello')
    assert len(result) == 5
    assert [len(p) for p in result] == [1, 2, 3, 4, 5]


def test_prefixes_are_prefixes_of_input():
    s = 'python'
    result = all_prefixes(s)
    assert result == [s[:i + 1] for i in range(len(s))]
    for i, p in enumerate(result):
        assert s.startswith(p)
        assert len(p) == i + 1
