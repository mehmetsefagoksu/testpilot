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
    # "baa" is rotation of "aab" or "aba"
    # Let's test "abcd", rotation of "bcda" or "cdab"
    assert cycpattern_check("abcd", "dabc") is True
    assert cycpattern_check("abcd", "cdab") is True

def test_no_match():
    assert cycpattern_check("abc", "d") is False
    assert cycpattern_check("short", "longerstring") is False
