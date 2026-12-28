from solution import cycpattern_check

def test_docstring_examples():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True

def test_rotations_and_substrings():
    # Exact match
    assert cycpattern_check("abcdef", "cde") is True
    # Rotated match
    # b = "cde", rotations: "cde", "dec", "ecd"
    # "dec" in "abcdef" ? No, "dec" not in "abcdef", but "ecd" is? Wait: "abcdef" substrings of len 3: "abc", "bcd", "cde", "def".
    # Let's test b = "dab", rotations: "dab", "abd", "bda" in "abcd". "dab" is rotation of "abd". "dab" is substring of "abcd" (a-b-c-d? no, d-a-b). Let's check "abcd", "dab": pat = "dabdab", substrings of len 3: "dab", "abd", "bda". "dab" is in "abcd"? Wait, "abcd" has "abc", "bcd". "dab" is not in "abcd".
    # Let's test "abcd", "bda": bda is rotation of dab/abd. "bda" in "abcd"? No.
    # What about "abcd", "bca"? bca is rotation of cab. "bca" is substring of "abcd".
    assert cycpattern_check("abcd", "bca") is True

def test_edge_cases_lengths():
    # len(b) > len(a)
    assert cycpattern_check("abc", "abcd") is False
    # len(b) == len(a)
    assert cycpattern_check("abc", "bca") is True
    assert cycpattern_check("abc", "acb") is False

def test_empty_strings():
    # Empty b
    assert cycpattern_check("abc", "") is True
    # Empty a
    assert cycpattern_check("", "a") is False
    # Both empty
    assert cycpattern_check("", "") is True

def test_single_characters():
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("a", "b") is False
    assert cycpattern_check("aa", "a") is True
