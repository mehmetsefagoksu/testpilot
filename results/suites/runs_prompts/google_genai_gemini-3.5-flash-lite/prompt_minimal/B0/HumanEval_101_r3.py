import pytest
from solution import words_string

def test_words_string_with_commas_and_spaces():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]

def test_words_string_with_only_commas():
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_words_string_empty():
    assert words_string("") == []

def test_words_string_only_spaces():
    assert words_string("   ") == []

def test_words_string_multiple_consecutive_delimiters():
    assert words_string("apple,, banana  cherry") == ["apple", "banana", "cherry"]

def test_words_string_single_word():
    assert words_string("Hello") == ["Hello"]

def test_words_string_no_spaces_with_commas():
    assert words_string("one,two,three") == ["one", "two", "three"]
