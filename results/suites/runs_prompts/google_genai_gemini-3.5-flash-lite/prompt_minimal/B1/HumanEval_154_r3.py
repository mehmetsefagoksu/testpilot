import pytest
from solution import cycpattern_check

def test_examples():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True

def test_exact_match():
    assert cycpattern_check("abcde", "cde") is True

def test_rotation_match():
    # "baa" is a rotation of "aab"
    # "aab" rotated left by 1 is "aba", rotated by 2 is "baa"
    # Let's check "abab", "aba" -> "aba" is a substring of "abab"
    assert cycpattern_check("abab", "aba") is True

def test_no_match():
    assert cycpattern_check("abcdef", "fed") is False

def test_same_length():
    assert cycpattern_check("abc", "bca") is True
    assert cycpattern_check("abc", "acb") is False
