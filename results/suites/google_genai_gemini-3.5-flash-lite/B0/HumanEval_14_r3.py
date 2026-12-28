from solution import all_prefixes


def test_all_prefixes_normal():
    """Test with a standard multi-character string."""
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_all_prefixes_single_character():
    """Test with a single-character string."""
    assert all_prefixes('z') == ['z']


def test_all_prefixes_empty_string():
    """Test with an empty string."""
    assert all_prefixes('') == []


def test_all_prefixes_longer_string():
    """Test with a longer string to verify progression."""
    assert all_prefixes('python') == ['p', 'py', 'pyt', 'pyth', 'pytho', 'python']


def test_all_prefixes_with_spaces_and_special_chars():
    """Test string containing spaces and special characters."""
    assert all_prefixes('a b!') == ['a', 'a ', 'a b', 'a b!']
