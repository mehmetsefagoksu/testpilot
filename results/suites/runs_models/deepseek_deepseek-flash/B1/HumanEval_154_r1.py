from solution import *


def test_doc_examples_false():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("efef", "eeff") is False


def test_doc_examples_true():
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("himenss", "simen") is True


def test_exact_string_match():
    assert cycpattern_check("hello", "hello") is True


def test_b_longer_than_a():
    assert cycpattern_check("abc", "abcd") is False
    assert cycpattern_check("a", "ab") is False
    assert cycpattern_check("", "abc") is False


def test_empty_b_is_always_true():
    assert cycpattern_check("abc", "") is True
    assert cycpattern_check("", "") is True
    assert cycpattern_check("xyz", "") is True


def test_empty_a_false():
    assert cycpattern_check("", "a") is False
    assert cycpattern_check("", "ab") is False


def test_single_char():
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("a", "b") is False
    assert cycpattern_check("ab", "b") is True
    assert cycpattern_check("ab", "c") is False


def test_rotation_at_start():
    # rotation of "bc" is "cb"
    assert cycpattern_check("cbxyz", "bc") is True


def test_rotation_at_end():
    assert cycpattern_check("xyzcb", "bc") is True


def test_no_rotation_present():
    assert cycpattern_check("abcdef", "xyz") is False


def test_three_char_rotations():
    # rotations of "abc": abc, bca, cab
    assert cycpattern_check("zzbca zz", "abc") is True
    assert cycpattern_check("zzcab zz", "abc") is True
    assert cycpattern_check("zzabc zz", "abc") is True
    assert cycpattern_check("zzacb zz", "abc") is False
    assert cycpattern_check("zzbacc zz", "abc") is False


def test_all_same_letters():
    assert cycpattern_check("aaaa", "aa") is True
    assert cycpattern_check("aaaa", "aaa") is True
    assert cycpattern_check("aaab", "aaa") is True


def test_all_same_letters_not_present():
    assert cycpattern_check("aba", "aaa") is False
    assert cycpattern_check("ab", "aa") is False


def test_window_boundary_lengths():
    # a and b same length but different
    assert cycpattern_check("abcd", "dcba") is False
    # a is rotation of b with equal length
    assert cycpattern_check("bca", "abc") is True
    assert cycpattern_check("cab", "abc") is True


def test_partial_matches_are_false():
    assert cycpattern_check("hell", "hello") is False
    assert cycpattern_check("abcabc", "aab") is False


def test_returns_bool_type():
    assert isinstance(cycpattern_check("hello", "ell"), bool)
    assert isinstance(cycpattern_check("hello", "xyz"), bool)
    assert isinstance(cycpattern_check("", ""), bool)


def test_repeated_rotations_match():
    assert cycpattern_check("ababa", "baab") is False
    assert cycpattern_check("cdab", "abcd") is True


def test_string_with_spaces():
    assert cycpattern_check("a b c", " b ") is True
    assert cycpattern_check("a b c", "ca") is False


def test_two_letter_patterns():
    assert cycpattern_check("ab", "ba") is True
    assert cycpattern_check("ab", "ab") is True
    assert cycpattern_check("ab", "aa") is False
    assert cycpattern_check("ba", "aa") is False
