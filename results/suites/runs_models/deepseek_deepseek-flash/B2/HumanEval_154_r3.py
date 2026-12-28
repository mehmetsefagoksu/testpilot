import pytest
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
    assert cycpattern_check("abcdef", "cde") is True


def test_rotation_matches():
    assert cycpattern_check("bca", "abc") is True
    assert cycpattern_check("abcd", "dab") is False
    assert cycpattern_check("abcd", "dabc") is True
    assert cycpattern_check("abcd", "cdab") is True


def test_no_match():
    assert cycpattern_check("abcdef", "acb") is False
    assert cycpattern_check("aaaa", "ab") is False


def test_rotations_of_a_found_at_any_position():
    assert cycpattern_check("zzzabc", "bca") is True
    assert cycpattern_check("zzzbca", "abc") is True


def test_b_shorter_than_a():
    assert cycpattern_check("abcde", "ab") is True
    assert cycpattern_check("abcde", "ea") is False


def test_b_longer_than_a():
    assert cycpattern_check("ab", "abc") is False
    assert cycpattern_check("a", "ab") is False


def test_single_character():
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("abc", "a") is True
    assert cycpattern_check("abc", "z") is False


def test_empty_b_is_substring():
    assert cycpattern_check("abc", "") is True
    assert cycpattern_check("", "") is True


def test_empty_a():
    assert cycpattern_check("", "a") is False
    assert cycpattern_check("", "ab") is False


def test_repeated_patterns():
    assert cycpattern_check("ababab", "abab") is True
    assert cycpattern_check("abcabc", "abc") is True
    assert cycpattern_check("abab", "abc") is False


def test_rotations_spanning_whole_a():
    assert cycpattern_check("bca", "cab") is True
    assert cycpattern_check("cab", "abc") is True


def test_case_sensitivity():
    assert cycpattern_check("Abc", "abc") is False
    assert cycpattern_check("Abc", "Abc") is True


def test_symbols_and_spaces():
    assert cycpattern_check("a b", " ba") is True
    assert cycpattern_check("a b", "ab ") is False
