from solution import cycpattern_check


def test_examples():
    """Test the examples provided in the docstring."""
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True


def test_exact_match():
    """Test when word `b` matches `a` exactly without rotation."""
    assert cycpattern_check("abcde", "abc") is True
    assert cycpattern_check("abcde", "cde") is True
    assert cycpattern_check("abcde", "bcd") is True


def test_rotations():
    """Test all possible rotations of word `b` as substrings."""
    # b = "abcd", rotations are abcd, bcda, cdab, dabc
    assert cycpattern_check("xyzbcdayz", "abcd") is True
    assert cycpattern_check("xyzcdabyz", "abcd") is True
    assert cycpattern_check("xyzdabxyz", "abcd") is True
    assert cycpattern_check("xyzabcdyz", "abcd") is True


def test_no_match():
    """Test when neither `b` nor any rotation appears in `a`."""
    assert cycpattern_check("abcde", "xyz") is False
    assert cycpattern_check("abcde", "ac") is False


def test_edge_case_equal_lengths():
    """Test when `a` and `b` have the exact same length."""
    assert cycpattern_check("abcd", "abcd") is True
    assert cycpattern_check("abcd", "bcda") is True
    assert cycpattern_check("abcd", "abdc") is False


def test_edge_case_b_longer_than_a():
    """Test when `b` is longer than `a`."""
    assert cycpattern_check("abc", "abcd") is False


def test_edge_case_single_character():
    """Test single character strings."""
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("a", "b") is False
    assert cycpattern_check("ab", "b") is True


def test_repeated_characters():
    """Test patterns with repeated characters."""
    assert cycpattern_check("aaaa", "aa") is True
    assert cycpattern_check("abca", "aa") is False
