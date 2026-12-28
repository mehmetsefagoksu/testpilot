from solution import cycpattern_check


def test_basic_true():
    # Example from docstring: "hello" and "ell" -> True
    assert cycpattern_check("hello", "ell") is True


def test_basic_false():
    # Example from docstring: "abcd" and "abd" -> False
    assert cycpattern_check("abcd", "abd") is False


def test_rotation_match():
    # Example from docstring: "abab" and "baa" -> True ("baa" is a rotation of "aab" or similar, wait:
    # b = "baa", pat = "baabaa". Rotations of "baa" are "baa", "aab", "aba".
    # In "abab", "aba" appears, and "aba" is a rotation of "baa".)
    assert cycpattern_check("abab", "baa") is True


def test_rotation_match_simen():
    # Example from docstring: "himenss" and "simen" -> True
    # "simen" rotations: "simen", "imens", "menss", "enssi", "nssim"
    # "menss" is a substring of "himenss".
    assert cycpattern_check("himenss", "simen") is True


def test_no_match_rotation():
    # Example from docstring: "efef" and "eeff" -> False
    assert cycpattern_check("efef", "eeff") is False


def test_whassup_psus():
    # Example from docstring: "whassup" and "psus" -> False
    assert cycpattern_check("whassup", "psus") is False


def test_exact_match():
    # Second word is identical to a substring in the first word
    assert cycpattern_check("banana", "nan") is True


def test_b_longer_than_a():
    # Pattern is longer than the string -> should return False
    assert cycpattern_check("cat", "caterpillar") is False


def test_identical_strings():
    # Identical strings of length > 0
    assert cycpattern_check("test", "test") is True


def test_empty_string_b():
    # If b is empty, len(b) = 0.
    # range(len(a) - 0 + 1) -> range(len(a) + 1)
    # pat = b + b = ""
    # a[i:i+0] == "" which is always True.
    # Should return True according to this implementation logic.
    assert cycpattern_check("abc", "") is True


def test_empty_string_a_and_b():
    assert cycpattern_check("", "") is True


def test_empty_string_a_non_empty_b():
    assert cycpattern_check("", "a") is False
