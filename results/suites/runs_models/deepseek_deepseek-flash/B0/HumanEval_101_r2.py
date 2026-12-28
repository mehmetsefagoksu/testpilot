import pytest
from solution import *


def test_example_comma_separated():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_example_with_multiple_commas():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


def test_empty_string():
    assert words_string("") == []


def test_single_word_no_separator():
    assert words_string("Hello") == ["Hello"]


def test_spaces_only():
    assert words_string("   ") == []


def test_commas_only():
    assert words_string(",,,") == []


def test_leading_and_trailing_spaces():
    assert words_string("  hi there  ") == ["hi", "there"]


def test_leading_and_trailing_commas():
    assert words_string(",hi,there,") == ["hi", "there"]


def test_consecutive_commas():
    assert words_string("a,,b") == ["a", "b"]


def test_commas_without_spaces():
    assert words_string("a,b,c") == ["a", "b", "c"]


def test_mixed_spaces_and_commas():
    assert words_string("a, b  c,d   e") == ["a", "b", "c", "d", "e"]


def test_comma_space_sequences():
    assert words_string("a , , b") == ["a", "b"]


def test_newlines_and_tabs_are_whitespace():
    assert words_string("a\nb\tc, d") == ["a", "b", "c", "d"]


def test_single_word_with_trailing_comma():
    assert words_string("word,") == ["word"]


def test_single_word_with_leading_comma():
    assert words_string(",word") == ["word"]


def test_only_spaces_and_commas():
    assert words_string(" , , ") == []


def test_preserves_case_and_punctuation():
    assert words_string("Hello, World!") == ["Hello", "World!"]


def test_numbers_as_words():
    assert words_string("1, 2 3") == ["1", "2", "3"]
