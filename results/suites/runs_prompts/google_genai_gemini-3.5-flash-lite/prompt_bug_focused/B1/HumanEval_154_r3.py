from solution import cycpattern_check

def test_docstring_examples():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True

def test_rotations_and_substrings():
    # b is exact substring
    assert cycpattern_check("abcdef", "cde") is True
    # b rotation is substring ("baa" rotation of "aab" or "aba", etc.)
    # "abab" has "baa": pat = "baabaa", subpart "baa" matches pat[1:4]
    assert cycpattern_check("abab", "aab") is True
    # b rotation not in a
    assert cycpattern_check("abcd", "dcba") is False
    # b longer than a
    assert cycpattern_check("abc", "abcd") is False
    # empty b or empty a
    assert cycpattern_check("abc", "") is True
    assert cycpattern_check("", "") is True
    assert cycpattern_check("", "a") is False

def test_boundaries_and_edges():
    # Length of a equals length of b
    assert cycpattern_check("abc", "bca") is True
    assert cycpattern_check("abc", "cab") is True
    assert cycpattern_check("abc", "acb") is False

    # Single character strings
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("a", "b") is False

    # Repetitive characters
    assert cycpattern_check("aaaa", "aa") is True
    assert cycpattern_check("aaaa", "aaa") is True
    assert cycpattern_check("aaaa", "aaaaa") is False
