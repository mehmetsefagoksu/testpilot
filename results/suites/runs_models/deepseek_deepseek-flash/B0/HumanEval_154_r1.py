import pytest
from solution import *


def test_example_false_abcd_abd():
    assert cycpattern_check("abcd", "abd") is False


def test_example_true_hello_ell():
    assert cycpattern_check("hello", "ell") is True


def test_example_false_whassup_psus():
    assert cycpattern_check("whassup", "psus") is False


def test_example_true_abab_baa():
    assert cycpattern_check("abab", "baa") is True


def test_example_false_efef_eeff():
    assert cycpattern_check("efef", "eeff") is False


def test_example_true_himenss_simen():
    assert cycpattern_check("himenss", "simen") is True


def test_exact_equal_words():
    assert cycpattern_check("abc", "abc") is True


def test_full_rotation_of_a():
    assert cycpattern_check("abcd", "cdab") is True
    assert cycpattern_check("abcd", "bcda") is True
    assert cycpattern_check("abcd", "dabc") is True


def test_b_longer_than_a():
    assert cycpattern_check("ab", "abc") is False


def test_empty_a():
    assert cycpattern_check("", "a") is False


def test_empty_b():
    # empty pattern always matches (pat[0:0] == a[0:0])
    assert cycpattern_check("abc", "") is True


def test_both_empty():
    assert cycpattern_check("", "") is True


def test_empty_a_empty_b():
    assert cycpattern_check("", "") is True


def test_single_char_match():
    assert cycpattern_check("a", "a") is True


def test_single_char_no_match():
    assert cycpattern_check("a", "b") is False


def test_substring_at_start():
    assert cycpattern_check("hello", "hel") is True


def test_substring_at_end():
    assert cycpattern_check("hello", "llo") is True


def test_rotation_at_start():
    assert cycpattern_check("abcd", "dab") is True


def test_rotation_at_end():
    assert cycpattern_check("abcd", "bcd") is True


def test_no_match_similar_chars():
    assert cycpattern_check("aaaa", "aaab") is False


def test_rotation_check_with_repeats():
    assert cycpattern_check("abcabc", "cab") is True


def test_unmatched_order():
    assert cycpattern_check("abcdef", "fde") is False


def test_longer_b_returns_false():
    assert cycpattern_check("abc", "abcd") is False


def test_boundary_len_equal_one_off():
    assert cycpattern_check("ab", "ba") is True
    assert cycpattern_check("ab", "ab") is True


def test_pattern_longer_than_a_single():
    assert cycpattern_check("a", "aa") is False


def test_rotation_present_with_digits():
    assert cycpattern_check("1234", "341") is True
    assert cycpattern_check("1234", "431") is False
