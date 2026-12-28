from solution import cycpattern_check


def test_basic_true():
    # Example from docstring: "hello" and "ell" -> True
    assert cycpattern_check("hello", "ell") is True


def test_basic_false():
    # Example from docstring: "abcd" and "abd" -> False
    assert cycpattern_check("abcd", "abd") is False


def test_rotation_match():
    # Example from docstring: "abab" and "baa" -> True ("baa" is a rotation of "aab" or "aba", wait:
    # "baa" rotations: "baa", "aab", "aba". "abab" contains "abab" which contains "aba".
    # Let's check pat for "baa": "baabaa". Substrings of length 3: "baa", "aab", "aba", "baa".
    # "abab" contains "aba". So it matches.
    assert cycpattern_check("abab", "baa") is True


def test_rotation_match_himenss():
    # Example from docstring: "himenss" and "simen" -> True
    assert cycpattern_check("himenss", "simen") is True


def test_no_rotation_match():
    # Example from docstring: "efef" and "eeff" -> False
    assert cycpattern_check("efef", "eeff") is False


def test_whassup_psus():
    # Example from docstring: "whassup" and "psus" -> False
    assert cycpattern_check("whassup", "psus") is False


def test_exact_match():
    # Second word is identical to a substring of the first
    assert cycpattern_check("abcdef", "cde") is True


def test_full_string_match():
    # Second word equals the first word entirely
    assert cycpattern_check("test", "test") is True


def test_b_longer_than_a():
    # If the second word is longer than the first, range(len(a) - l + 1) is empty -> False
    assert cycpattern_check("abc", "abcd") is False


def test_single_character_match():
    assert cycpattern_check("a", "a") is True


def test_single_character_no_match():
    assert cycpattern_check("a", "b") is False
