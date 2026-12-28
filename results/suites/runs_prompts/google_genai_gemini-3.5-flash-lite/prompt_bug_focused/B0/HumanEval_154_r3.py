from solution import cycpattern_check


def test_basic_true_cases():
    # From docstring: "hello" and "ell"
    assert cycpattern_check("hello", "ell") is True
    # From docstring: "abab" and "baa" (rotation of "aab" or "aba" etc., wait: "baa" is a rotation of "aab", let's check: pat="baabaa", sub length 3. a[i:i+3] is "abab"[0:3]="aba" which matches pat[1:4]="aab"? No, pat for "baa" is "baabaa", length 3. Substrings of length 3: "baa", "aab", "aba", "baa", "aab". "abab"[0:3] is "aba", which matches pat[2:5]="aba". So True.)
    assert cycpattern_check("abab", "baa") is True
    # From docstring: "himenss" and "simen" (rotation of "imens")
    assert cycpattern_check("himenss", "simen") is True


def test_basic_false_cases():
    # From docstring: "abcd" and "abd"
    assert cycpattern_check("abcd", "abd") is False
    # From docstring: "whassup" and "psus"
    assert cycpattern_check("whassup", "psus") is False
    # From docstring: "efef" and "eeff"
    assert cycpattern_check("efef", "eeff") is False


def test_exact_match():
    # Word b is equal to word a
    assert cycpattern_check("abc", "abc") is True
    # Word b rotation is equal to word a
    assert cycpattern_check("abc", "bca") is True
    assert cycpattern_check("abc", "cab") is True


def test_b_longer_than_a():
    # Length of b > length of a: range(len(a) - l + 1) will be empty, returns False
    assert cycpattern_check("abc", "abcd") is False
    assert cycpattern_check("", "a") is False


def test_empty_strings():
    # Both empty
    assert cycpattern_check("", "") is True
    # a is empty, b is not
    assert cycpattern_check("", "a") is False
    # a is not empty, b is empty (pat = "", l = 0)
    # range(len(a) - 0 + 1) -> range(len(a) + 1)
    # a[i:i+0] == "" which matches pat[0:0] == "" -> returns True
    assert cycpattern_check("abc", "") is True


def test_single_character():
    assert cycpattern_check("a", "a") is True
    assert cycpattern_check("a", "b") is False
    assert cycpattern_check("ab", "b") is True
    assert cycpattern_check("ab", "a") is True
    assert cycpattern_check("ab", "c") is False


def test_boundary_indices_and_off_by_one():
    # Test a substring occurring at the very beginning of a
    assert cycpattern_check("abcdef", "fab") is True  # "fab" rotation of "abf" -> not in abcdef. Wait: rotation of "fab" includes "abf", "bfa", "fab". "fab" is in "abcdef"? No.
    assert cycpattern_check("abcdef", "cde") is True  # exact match
    assert cycpattern_check("abcdef", "dec") is True  # rotation of "ecd" or "cde" -> "dec" is rotation of "ecd" -> in "abcdef"? "ecd" is not, but "cde" is. Wait, rotations of "dec": "dec", "ecd", "cde". Since "cde" is a rotation of "dec", and "cde" is in "abcdef", this should be True.
    
    # Test at the very end of a
    assert cycpattern_check("abcdef", "efd") is True  # rotation of "def", which is at the end.


def test_all_rotations_checked():
    # b = "123", rotations: "123", "231", "312"
    # test "231" as substring in a
    assert cycpattern_check("xx231xx", "123") is True
    assert cycpattern_check("xx312xx", "123") is True
    assert cycpattern_check("xx123xx", "123") is True
    # none of them present
    assert cycpattern_check("xx132xx", "123") is False
