from solution import cycpattern_check


def test_basic_true_cases():
    # "ell" is a substring of "hello"
    assert cycpattern_check("hello", "ell") is True
    # "baa" is a rotation of "aab" (wait, pat for "baa" is "baabaa", rotations of "baa" are "baa", "aab", "aba". "abab" contains "aba", which is a rotation of "baa").
    assert cycpattern_check("abab", "baa") is True
    # "simen" -> rotations include "imens", "menss", "enssi", "nssim", "ssime", "simen".
    # "himenss" contains "imens" (rotation of "simen") at index 1.
    assert cycpattern_check("himenss", "simen") is True


def test_basic_false_cases():
    # "abd" or its rotations are not in "abcd"
    assert cycpattern_check("abcd", "abd") is False
    # "psus" or its rotations are not in "whassup"
    assert cycpattern_check("whassup", "psus") is False
    # Length mismatch / impossible rotation matching
    assert cycpattern_check("efef", "eeff") is False


def test_exact_match():
    # The word itself is a rotation of itself (0 shift)
    assert cycpattern_check("abcde", "bcd") is True


def test_rotation_matches():
    # b = "ab", pat = "abab", rotations are "ab" and "ba"
    # "ba" is present in "x bax" -> "xba" -> "ba"
    assert cycpattern_check("xba", "ab") is True
    assert cycpattern_check("xab", "ab") is True


def test_b_longer_than_a():
    # If the pattern is longer than the string, range(len(a) - l + 1) will be empty
    assert cycpattern_check("abc", "abcd") is False


def test_b_equal_length_to_a():
    assert cycpattern_check("abc", "bca") is True
    assert cycpattern_check("abc", "acb") is False


def test_single_character():
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("a", "b") is False
