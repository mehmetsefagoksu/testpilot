import pytest
from solution import cycpattern_check


def test_cycpattern_check_basic_true():
    # "ell" is a substring of "hello"
    assert cycpattern_check("hello", "ell") is True


def test_cycpattern_check_basic_false():
    # "abd" or its rotations are not substrings of "abcd"
    assert cycpattern_check("abcd", "abd") is False


def test_cycpattern_check_rotation_true():
    # "baa" is a rotation of "aab" (or similar), and "baa" is a substring of "abab" ('abab' contains 'aba', 'bab', etc. Wait:
    # "abab" has rotations of "baa": "baa", "aab", "aba". "abab"[1:4] is "bab", "abab"[0:3] is "aba".
    # Let's check "baa" rotations: "baa", "aab", "aba". "aba" is in "abab".
    assert cycpattern_check("abab", "baa") is True


def test_cycpattern_check_rotation_false():
    # "eeff" and its rotations ("effe", "ffee", "feef") are not in "efef"
    assert cycpattern_check("efef", "eeff") is False


def test_cycpattern_check_complex_true():
    # "simen" -> rotations include "imens", "mensi", "ensim", "nsime", "simen"
    # "himenss" contains "imens" (index 1 to 6)
    assert cycpattern_check("himenss", "simen") is True


def test_cycpattern_check_whassup_false():
    assert cycpattern_check("whassup", "psus") is False


def test_cycpattern_check_exact_match():
    assert cycpattern_check("test", "test") is True


def test_cycpattern_check_single_char():
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("a", "b") is False


def test_cycpattern_check_pattern_longer_than_string():
    assert cycpattern_check("abc", "abcd") is False
