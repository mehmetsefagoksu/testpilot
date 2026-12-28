from solution import all_prefixes


def test_all_prefixes_normal():
    """Test with a standard string."""
    assert all_prefixes("abc") == ["a", "ab", "abc"]


def test_all_prefixes_single_char():
    """Test with a single character string (boundary case)."""
    assert all_prefixes("a") == ["a"]


def test_all_prefixes_empty_string():
    """Test with an empty string (edge case for loop and length)."""
    assert all_prefixes("") == []


def test_all_prefixes_longer_string():
    """Test with a longer string to ensure all indices are handled correctly."""
    assert all_prefixes("python") == ["p", "py", "pyt", "pyth", "pytho", "python"]


def test_all_prefixes_with_spaces_and_special_chars():
    """Test that spaces and special characters are preserved properly."""
    assert all_prefixes("a b!") == ["a", "a ", "a b", "a b!"]
