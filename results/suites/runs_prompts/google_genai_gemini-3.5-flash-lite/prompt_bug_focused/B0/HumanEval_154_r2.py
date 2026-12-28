from solution import cycpattern_check


def test_normal_cases():
    # Provided examples
    assert cycpattern_check("abcd", "abd") is False
    assert cycpattern_check("hello", "ell") is True
    assert cycpattern_check("whassup", "psus") is False
    assert cycpattern_check("abab", "baa") is True
    assert cycpattern_check("efef", "eeff") is False
    assert cycpattern_check("himenss", "simen") is True


def test_exact_match():
    # b is identical to a
    assert cycpattern_check("abc", "abc") is True
    # b rotation is identical to a
    assert cycpattern_check("abc", "bca") is True
    assert cycpattern_check("abc", "cab") is True


def test_pattern_longer_than_string():
    # len(b) > len(a) -> range(len(a) - l + 1) will be empty range(- values)
    assert cycpattern_check("a", "ab") is False
    assert cycpattern_check("", "a") is False


def test_empty_strings():
    # Both empty
    assert cycpattern_check("", "") is True
    # a is empty, b is not
    assert cycpattern_check("", "a") is False
    # a is not empty, b is empty
    # len(b) = 0. range(len(a) - 0 + 1) -> range(len(a) + 1)
    # pat = "" + "" = ""
    # a[i:i+0] == "" which equals pat[0:0], returns True at i=0
    assert cycpattern_check("abc", "") is True


def test_rotations_coverage():
    # Test all possible rotation starting indices in pat (j from 0 to l)
    # b = "abc", pat = "abcabc"
    # Rotations: "abc" (j=0), "bca" (j=1), "cab" (j=2)
    # Let's test string containing each specific rotation explicitly
    assert cycpattern_check("xyzabcxyz", "bca") is True  # rotation at j=1
    assert cycpattern_check("xyzcabxyz", "bca") is True  # rotation at j=2
    assert cycpattern_check("xyzabcxyz", "abc") is True  # rotation at j=0
    # j can go up to l (inclusive) because pat has length 2*l,
    # so pat[l:l+l] is the second copy of b (j = l).
    assert cycpattern_check("xyzabcxyz", "abc") is True


def test_boundary_lengths():
    # len(a) == len(b)
    assert cycpattern_check("abc", "cab") is True
    assert cycpattern_check("abc", "acb") is False


def test_no_match_near_end():
    # Substring matches partway but not fully at the end
    assert cycpattern_check("abcd", "de") is False
    assert cycpattern_check("abcde", "cdef") is False
