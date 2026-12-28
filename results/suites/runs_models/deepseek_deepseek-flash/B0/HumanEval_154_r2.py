import pytest
from solution import cycpattern_check


def test_docstring_examples():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True


def test_exact_match():
    assert cycpattern_check("abc", "abc") is True
    assert cycpattern_check("hello", "hello") is True


def test_single_character():
    assert cycpattern_check("abc", "b") is True
    assert cycpattern_check("abc", "z") is False


def test_all_rotations_found():
    # "abc" rotations: abc, bca, cab
    assert cycpattern_check("xxabcxx", "abc") is True
    assert cycpattern_check("xxbcaxx", "abc") is True
    assert cycpattern_check("xxcabxx", "abc") is True
    assert cycpattern_check("xxacbxx", "abc") is False


def test_b_longer_than_a():
    assert cycpattern_check("ab", "abc") is False
    assert cycpattern_check("a", "aa") is False


def test_empty_b():
    # empty pattern is a substring (rotation) of anything
    assert cycpattern_check("abc", "") is True
    assert cycpattern_check("", "") is True


def test_empty_a():
    # b non-empty, no substring can match
    assert cycpattern_check("", "a") is False
    assert cycpattern_check("", "abc") is False


def test_run_at_both_ends():
    # match only possible at the very start or very end of a
    assert cycpattern_check("abczzz", "abc") is True
    assert cycpattern_check("zzzabc", "abc") is True
    assert cycpattern_check("zzcabzz", "abc") is True


def test_repeated_characters():
    assert cycpattern_check("aaaa", "aa") is True
    assert cycpattern_check("aaaa", "aaa") is True
    assert cycpattern_check("aaaa", "aaaa") is True
    assert cycpattern_check("aaaa", "b") is False


def test_rotation_across_boundary_requirements():
    # "abcd" rotations: abcd, bcda, cdab, dabc
    assert cycpattern_check("zzdabczz", "abcd") is True
    assert cycpattern_check("zzcdabzz", "abcd") is True
    assert cycpattern_check("zzabcdzz", "abcd") is True
    assert cycpattern_check("zzdcbazz", "abcd") is False


def test_non_rotation_permutation_rejected():
    # "lsienm" is not a rotation of "simen"
    assert cycpattern_check("himenss", "lsienm") is False
    # "hello" with "hlelo" -> no rotation of "olle" etc.
    assert cycpattern_check("abcdef", "bac") is False


def test_case_sensitive():
    assert cycpattern_check("Hello", "ell") is True
    assert cycpattern_check("Hello", "Ell") is False
    assert cycpattern_check("ABC", "abc") is False
