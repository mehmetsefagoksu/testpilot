import pytest
from solution import words_string

def test_words_string_example_1():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]

def test_words_string_example_2():
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_words_string_empty():
    assert words_string("") == []

def test_words_string_only_spaces():
    assert words_string("   ") == []

def test_words_string_only_commas():
    assert words_string(",,,") == []

def test_words_string_mixed_delimiters():
    assert words_string("apple, banana orange,pear") == ["apple", "banana", "orange", "pear"]

def test_words_string_single_word():
    assert words_string("Hello") == ["Hello"]

def test_words_string_consecutive_delimiters():
    assert words_string("hello,, world  python") == ["hello", "world", "python"]
