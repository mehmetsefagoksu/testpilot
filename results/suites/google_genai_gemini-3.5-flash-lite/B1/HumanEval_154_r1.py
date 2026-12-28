from solution import cycpattern_check

def test_examples():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True

def test_rotations_and_substrings():
    # Exact match
    assert cycpattern_check("abcdef", "cde") is True
    # Rotation match ("baa" -> rotations: "baa", "aab", "aba")
    assert cycpattern_check("abab", "aab") is True
    assert cycpattern_check("abab", "aba") is True
    # "dc" is a rotation of "cd", which is a substring of "abcd"
    assert cycpattern_check("abcd", "dc") is True
    # Second word longer than first word
    assert cycpattern_check("abc", "abcd") is False
    # Empty strings handling
    assert cycpattern_check("", "") is True
    assert cycpattern_check("abc", "") is True
    assert cycpattern_check("", "abc") is False
