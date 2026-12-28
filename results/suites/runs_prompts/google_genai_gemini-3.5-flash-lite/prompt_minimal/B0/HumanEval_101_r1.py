import pytest
from solution import words_string

def test_words_string_with_commas_and_spaces():
    s = "Hi, my name is John"
    assert words_string(s) == ["Hi", "my", "name", "is", "John"]

def test_words_string_with_only_commas():
    s = "One, two, three, four, five, six"
    assert words_string(s) == ["One", "two", "three", "four", "five", "six"]

def test_words_string_empty():
    assert words_string("") == []

def test_words_string_only_spaces():
    assert words_string("   ") == []

def test_words_string_multiple_consecutive_separators():
    s = "apple,, banana   cherry"
    assert words_string(s) == ["apple", "banana", "cherry"]

def test_words_string_single_word():
    assert words_string("Hello") == ["Hello"]

def test_words_string_special_characters():
    s = "hello,world! test"
    # Depending on implementation, commas turn to spaces, then split() splits on whitespace
    assert words_string(s) == ["hello", "world!", "test"]
