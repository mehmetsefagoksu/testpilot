import pytest
from solution import words_string

def test_empty_string():
    assert words_string("") == []

def test_comma_separated():
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_space_separated():
    assert words_string("Hi my name is John") == ["Hi", "my", "name", "is", "John"]

def test_mixed_separators():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]

def test_multiple_consecutive_separators():
    assert words_string("apple,,banana   orange") == ["apple", "banana", "orange"]

def test_leading_and_trailing_separators():
    assert words_string(",,hello world, ") == ["hello", "world"]

def test_single_word():
    assert words_string("Word") == ["Word"]

def test_only_separators():
    assert words_string(", , , , ") == []
