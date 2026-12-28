from solution import *


def test_docstring_examples():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True


def test_exact_match():
    assert cycpattern_check("abc", "abc") is True
    assert cycpattern_check("xabcx", "abc") is True


def test_equal_length_rotations():
    assert cycpattern_check("bca", "abc") is True
    assert cycpattern_check("cab", "abc") is True
    assert cycpattern_check("cba", "abc") is False
    assert cycpattern_check("a", "a") is True


def test_single_char_pattern():
    assert cycpattern_check("a", "b") is False
    assert cycpattern_check("ab", "b") is True
    assert cycpattern_check("ab", "c") is False


def test_pattern_longer_than_word():
    assert cycpattern_check("a", "aa") is False
    assert cycpattern_check("abc", "abcd") is False
    assert cycpattern_check("", "a") is False


def test_empty_pattern():
    assert cycpattern_check("abc", "") is True
    assert cycpattern_check("", "") is True


def test_empty_word():
    assert cycpattern_check("", "a") is False
    assert cycpattern_check("", "ab") is False


def test_rotation_found_at_last_position():
    assert cycpattern_check("xyzcab", "abc") is True
    assert cycpattern_check("xyzabc", "abc") is True


def test_repeated_characters():
    assert cycpattern_check("aaaa", "aa") is True
    assert cycpattern_check("aaa", "aaaa") is False
    assert cycpattern_check("ababab", "baba") is True
