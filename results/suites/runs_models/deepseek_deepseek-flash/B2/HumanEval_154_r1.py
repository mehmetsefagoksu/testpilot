import pytest
from solution import cycpattern_check


def test_docstring_examples():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True


def test_exact_match_substring():
    assert cycpattern_check("abcd", "abc") is True
    assert cycpattern_check("abcd", "bcd") is True
    assert cycpattern_check("abcd", "abcd") is True


def test_rotations_found():
    # rotations of "abc": abc, bca, cab
    assert cycpattern_check("zzbcaZZ", "abc") is True
    assert cycpattern_check("zzcabZZ", "abc") is True
    assert cycpattern_check("zzabcZZ", "abc") is True
    # rotations of "abc" not present
    assert cycpattern_check("zzacbZZ", "abc") is False


def test_single_character_b():
    assert cycpattern_check("hello", "l") is True
    assert cycpattern_check("hello", "h") is True
    assert cycpattern_check("hello", "z") is False


def test_empty_b():
    # empty string is a substring of anything (rotation of "" is "")
    assert cycpattern_check("abc", "") is True
    assert cycpattern_check("", "") is True


def test_empty_a():
    assert cycpattern_check("", "a") is False
    assert cycpattern_check("", "ab") is False


def test_a_shorter_than_b():
    assert cycpattern_check("ab", "abc") is False
    assert cycpattern_check("a", "aa") is False


def test_repeated_characters():
    assert cycpattern_check("aaaa", "aa") is True
    assert cycpattern_check("aaa", "aaaa") is False
    assert cycpattern_check("ababab", "abab") is True


def test_no_rotation_present_all_distinct():
    assert cycpattern_check("abcdef", "bad") is False
    assert cycpattern_check("abcdef", "acb") is False


def test_match_at_end_of_a():
    # rotations of "llo": llo, lol, oll
    assert cycpattern_check("xxxxllo", "llo") is True
    assert cycpattern_check("xxxxlol", "llo") is True
    assert cycpattern_check("xxxxoll", "llo") is True
    assert cycpattern_check("xxxxolx", "llo") is False


def test_two_char_rotations():
    # rotations of "ab": ab, ba
    assert cycpattern_check("xxab", "ab") is True
    assert cycpattern_check("xxba", "ab") is True
    assert cycpattern_check("xxaa", "ab") is False


def test_digits_and_symbols():
    assert cycpattern_check("12345", "345") is True
    # "123" itself appears in "12345"
    assert cycpattern_check("12345", "123") is True
    # "451" is not a rotation of any 3-char window of "12345"
    assert cycpattern_check("12345", "451") is False
    assert cycpattern_check("!!??", "??!!") is True


def test_same_length_different_order():
    assert cycpattern_check("abc", "bca") is True
    assert cycpattern_check("abc", "cab") is True
    assert cycpattern_check("abc", "cba") is False


def test_single_char_words():
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("a", "b") is False
