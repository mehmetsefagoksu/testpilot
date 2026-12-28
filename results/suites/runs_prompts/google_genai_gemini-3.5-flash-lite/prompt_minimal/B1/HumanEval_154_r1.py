import pytest
from solution import cycpattern_check

def test_examples():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True

def test_rotations():
    # "baa" rotations: "baa", "aab", "aba"
    # "abab" contains "aba" (index 0 to 2) and "bab" (index 1 to 3)
    assert cycpattern_check("abab", "aab") is True
    assert cycpattern_check("abab", "aba") is True

def test_exact_match():
    assert cycpattern_check("abcd", "bc") is True
    assert cycpattern_check("abcd", "abcd") is True

def test_no_match():
    assert cycpattern_check("abcde", "f") is False
    assert cycpattern_check("abcde", "fed") is False

def test_edge_cases():
    # Pattern longer than string
    assert cycpattern_check("a", "ab") is False
    # Empty strings (depending on behavior)
    assert cycpattern_check("", "") is True
