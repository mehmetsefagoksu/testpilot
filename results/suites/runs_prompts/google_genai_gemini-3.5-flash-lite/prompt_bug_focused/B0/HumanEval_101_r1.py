from solution import words_string

def test_empty_string():
    """Test that an empty string returns an empty list."""
    assert words_string("") == []

def test_comma_separated():
    """Test string separated strictly by commas."""
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_space_separated():
    """Test string separated strictly by spaces."""
    assert words_string("Hi my name is John") == ["Hi", "my", "name", "is", "John"]

def test_mixed_separators():
    """Test string separated by a mix of commas and spaces."""
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]

def test_multiple_consecutive_separators():
    """Test that multiple consecutive commas/spaces are handled correctly via .split()."""
    assert words_string("a,,b   c") == ["a", "b", "c"]

def test_leading_and_trailing_separators():
    """Test that leading and trailing spaces/commas are ignored by .split()."""
    assert words_string(", , hello , world , ") == ["hello", "world"]

def test_single_word():
    """Test a single word with no separators."""
    assert words_string("Hello") == ["Hello"]

def test_only_separators():
    """Test a string containing only commas and spaces."""
    assert words_string(", , , , ") == []
