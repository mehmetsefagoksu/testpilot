from solution import cycpattern_check

def test_examples():
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True

def test_rotations():
    # b = "abc", rotations: "abc", "bca", "cab"
    assert cycpattern_check("xyzabcxyz", "cab") is True
    assert cycpattern_check("xyzabcxyz", "bca") is True
    assert cycpattern_check("xyzabcxyz", "abc") is True
    assert cycpattern_check("xyzabcxyz", "acb") is False

def test_exact_match():
    assert cycpattern_check("python", "python") is True
    assert cycpattern_check("python", "pythons") is False

def test_empty_and_edge_cases():
    # Empty string b
    assert cycpattern_check("abc", "") is True
    assert cycpattern_check("", "") is True
    assert cycpattern_check("", "a") is False

def test_single_char():
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("a", "b") is False
    assert cycpattern_check("ab", "b") is True
