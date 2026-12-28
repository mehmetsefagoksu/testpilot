from solution import *

def test_empty_string():
    """Test that an empty string returns an empty list."""
    assert words_string("") == []

def test_comma_separated():
    """Test string separated only by commas."""
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_mixed_separators():
    """Test string separated by commas and spaces as in the docstring example."""
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]

def test_only_spaces():
    """Test string containing only spaces."""
    assert words_string("   ") == []

def test_only_commas():
    """Test string containing only commas."""
    assert words_string(",,,") == []

def test_multiple_consecutive_separators():
    """Test that multiple consecutive commas and spaces are handled correctly by split()."""
    assert words_string("a,,   b, c") == ["a", "b", "c"]

def test_single_word():
    """Test a string with a single word and no separators."""
    assert words_string("Hello") == ["Hello"]

def test_leading_trailing_separators():
    """Test string with leading and trailing commas/spaces."""
    assert words_string(" , hello , world, ") == ["hello", "world"]
