import pytest
from solution import cycpattern_check


def test_basic_true():
    # "ell" is a substring of "hello"
    assert cycpattern_check("hello", "ell") is True


def test_basic_false():
    # "abd" is not a substring of "abcd"
    assert cycpattern_check("abcd", "abd") is False


def test_rotation_match():
    # "baa" is a rotation of "aab", and "aab" or its rotations can be found in "abab"
    # Rotations of "baa": "baa", "aab", "aba"
    # "abab" contains "aba" (rotation of "baa")
    assert cycpattern_check("abab", "baa") is True


def test_another_rotation_match():
    # "simen" rotations include "imens", "menss", "enssi", "nssim", "ssime", "simen"
    # "himenss" contains "imens" which is a rotation of "simen"
    assert cycpattern_check("himenss", "simen") is True


def test_same_length_non_rotation_match():
    assert cycpattern_check("efef", "eeff") is False


def test_exact_match():
    assert cycpattern_check("abcdef", "cde") is True


def test_full_string_rotation():
    assert cycpattern_check("abcdef", "fabcde") is True


def test_pattern_longer_than_string():
    assert cycpattern_check("abc", "abcd") is False


def test_empty_pattern():
    # Depending on string slicing behavior, empty string "" in "abc"
    # range(len(a) - 0 + 1) -> range(4)
    # a[i:i+0] is ""
    # pat[j:j+0] is ""
    # They match at i=0, j=0.
    assert cycpattern_check("abc", "") is True
