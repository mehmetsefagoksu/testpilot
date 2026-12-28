import pytest
from solution import words_string

def test_example_1():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]

def test_example_2():
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_empty_string():
    assert words_string("") == []

def test_only_spaces_and_commas():
    assert words_string(" , , ") == []

def test_single_word():
    assert words_string("Hello") == ["Hello"]

def test_multiple_consecutive_separators():
    assert words_string("Hello,, world   test") == ["Hello", "world", "test"]
