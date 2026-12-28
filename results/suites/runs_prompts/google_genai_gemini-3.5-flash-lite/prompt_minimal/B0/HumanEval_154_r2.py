import pytest
from solution import cycpattern_check


def test_basic_true():
    # "ell" is a substring of "hello"
    assert cycpattern_check("hello", "ell") is True


def test_basic_false():
    # "abd" or its rotations are not substrings of "abcd"
    assert cycpattern_check("abcd", "abd") is False


def test_rotation_match():
    # "baa" is a rotation of "aab" or "aba", and "baa" is a substring of "abab" ("abab"[1:4] = "bab", wait: "abab"[1:4] is length 3 -> "bab". 
    # Let's check: "abab" contains "aba" or "bab". "baa" rotations: "baa", "aab", "aba". 
    # "aba" is a substring of "abab". So it returns True.
    assert cycpattern_check("abab", "baa") is True


def test_no_rotation_match():
    # "eeff" rotations are "eeff", "effe", "ffee", "feee". None are substrings of "efef".
    assert cycpattern_check("efef", "eeff") is False


def test_another_rotation_match():
    # "simen" rotations include "imens", "menss", "enssi", etc. 
    # "himenss" contains "imens" starting at index 1.
    assert cycpattern_check("himenss", "simen") is True


def test_false_case_whassup():
    assert cycpattern_check("whassup", "psus") is False


def test_exact_match():
    assert cycpattern_check("abcdef", "cde") is True


def test_full_string_rotation():
    assert cycpattern_check("abcde", "eabcd") is True


def test_pattern_longer_than_string():
    assert cycpattern_check("abc", "abcd") is False


def test_empty_pattern():
    # Depending on implementation, empty string might behave in a certain way. 
    # Here len(b) = 0, range(3 - 0 + 1) -> range(4), pat = "", loop checks a[i:i+0] == "" which is True.
    assert cycpattern_check("abc", "") is True
