import pytest
from solution import *


def test_docstring_examples():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True


def test_exact_substring():
    assert cycpattern_check("hello", "hello") is True
    assert cycpattern_check("abcxyzdef", "xyz") is True


def test_single_character():
    # Any single character in a is a rotation of b if present
    assert cycpattern_check("abc", "b") is True
    assert cycpattern_check("abc", "z") is False
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("a", "b") is False


def test_rotations():
    # "abc" rotations: abc, bca, cab
    assert cycpattern_check("xxbcaxx", "bca") is True
    assert cycpattern_check("xxcabxx", "abc") is True
    assert cycpattern_check("xxacbxx", "abc") is False


def test_b_longer_than_a():
    assert cycpattern_check("ab", "abc") is False
    assert cycpattern_check("", "a") is False
    assert cycpattern_check("abc", "abcd") is False


def test_empty_second_word():
    # Empty b matches the empty substring repeatedly
    assert cycpattern_check("abc", "") is True
    assert cycpattern_check("", "") is True


def test_empty_first_word():
    assert cycpattern_check("", "a") is False
    assert cycpattern_check("", "ab") is False


def test_match_at_beginning_and_end():
    # Rotation at the very start
    assert cycpattern_check("cabxx", "abc") is True
    # Rotation at the very end
    assert cycpattern_check("xxcab", "abc") is True


def test_no_match_adjacent_window():
    # Substrings of a are not rotations of b
    assert cycpattern_check("abcdef", "xyz") is False
    assert cycpattern_check("aaaa", "ab") is False
    assert cycpattern_check("abac", "abca") is False


def test_repeated_characters():
    assert cycpattern_check("aaaaa", "aa") is True
    assert cycpattern_check("ababab", "baba") is True
    assert cycpattern_check("ababab", "bbaa") is False
