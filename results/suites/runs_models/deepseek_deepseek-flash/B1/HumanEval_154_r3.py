from solution import *


def test_docstring_examples():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True


def test_exact_substring():
    assert cycpattern_check("abcdef", "abc") is True
    assert cycpattern_check("abcdef", "def") is True
    assert cycpattern_check("abcdef", "bcd") is True


def test_rotation_substring():
    assert cycpattern_check("xyz", "yzx") is True
    assert cycpattern_check("xyz", "zxy") is True
    assert cycpattern_check("aaaa", "a") is True


def test_single_char():
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("a", "b") is False


def test_b_longer_than_a():
    assert cycpattern_check("ab", "abc") is False
    assert cycpattern_check("", "abc") is False
    assert cycpattern_check("abc", "abcd") is False


def test_empty_b():
    assert cycpattern_check("abc", "") is True
    assert cycpattern_check("", "") is True


def test_empty_a():
    assert cycpattern_check("", "a") is False


def test_full_match():
    assert cycpattern_check("abc", "bca") is True
    assert cycpattern_check("abc", "cab") is True
    assert cycpattern_check("abc", "acb") is False


def test_no_match():
    assert cycpattern_check("abcdef", "xyz") is False
    assert cycpattern_check("aaaa", "b") is False


def test_repeated_patterns():
    assert cycpattern_check("ababab", "abab") is True
    assert cycpattern_check("ababab", "baba") is True
    assert cycpattern_check("ababab", "aaab") is False


def test_numbers_as_strings():
    assert cycpattern_check("12345", "345") is True
    assert cycpattern_check("12345", "451") is False
    assert cycpattern_check("45231", "452") is True
