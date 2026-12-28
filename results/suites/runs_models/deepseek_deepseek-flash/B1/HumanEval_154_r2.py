import pytest

from solution import *


def test_docstring_examples():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True


def test_direct_substring():
    assert cycpattern_check("abcd", "bc") is True
    assert cycpattern_check("abcd", "abcd") is True
    assert cycpattern_check("abcd", "ab") is True
    assert cycpattern_check("abcd", "cd") is True


def test_rotation_is_substring():
    assert cycpattern_check("abcd", "cdab") is True
    assert cycpattern_check("abcd", "dabc") is True
    assert cycpattern_check("abcd", "bcda") is True


def test_b_longer_than_a():
    assert cycpattern_check("ab", "abc") is False
    assert cycpattern_check("", "a") is False
    assert cycpattern_check("a", "ab") is False


def test_empty_b():
    assert cycpattern_check("abcd", "") is True
    assert cycpattern_check("", "") is True


def test_empty_a():
    assert cycpattern_check("", "a") is False


def test_single_characters():
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("a", "b") is False
    assert cycpattern_check("ab", "a") is True
    assert cycpattern_check("ab", "b") is True
    assert cycpattern_check("ab", "c") is False


def test_repeated_characters():
    assert cycpattern_check("aaa", "aa") is True
    assert cycpattern_check("aaa", "a") is True
    assert cycpattern_check("aaa", "aaaa") is False


def test_no_match_needs_rotation_wrap():
    assert cycpattern_check("abca", "bca") is True
    assert cycpattern_check("abcab", "cab") is True
    assert cycpattern_check("abc", "cba") is False


def test_b_already_longer_no_rotation_fit():
    assert cycpattern_check("xyz", "zyx") is False
    assert cycpattern_check("xyz", "yzx") is True
    assert cycpattern_check("xyz", "zxy") is True


def test_case_sensitivity():
    assert cycpattern_check("Hello", "ell") is True
    assert cycpattern_check("Hello", "ELL") is False


def test_numeric_strings():
    assert cycpattern_check("12345", "345") is True
    assert cycpattern_check("12345", "451") is False
    assert cycpattern_check("123451", "451") is True


def test_substring_at_end_only():
    assert cycpattern_check("xxxxab", "ab") is True
    assert cycpattern_check("xxxxab", "ax") is True
    assert cycpattern_check("xxxxab", "xa") is True
    assert cycpattern_check("xxxxqq", "qx") is True
    assert cycpattern_check("xxxxqq", "zz") is False


def test_longer_strings():
    assert cycpattern_check("abcdefg", "defg") is True
    assert cycpattern_check("abcdefg", "fgabc") is False
    assert cycpattern_check("fgabcde", "fgabc") is True
    assert cycpattern_check("zzxyzzy", "yzx") is True
    assert cycpattern_check("zzxyzzy", "xzy") is False


def test_all_rotations_check():
    assert cycpattern_check("x" * 4 + "abc", "bca") is True
    assert cycpattern_check("x" * 4 + "abc", "cab") is True
    assert cycpattern_check("x" * 4 + "abc", "acb") is False
