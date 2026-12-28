import pytest
from solution import *


def test_doc_example_first():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_doc_example_second():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"]


def test_empty_string():
    assert words_string("") == []


def test_single_word():
    assert words_string("hello") == ["hello"]


def test_single_comma():
    assert words_string(",") == []


def test_space_only():
    assert words_string("   ") == []


def test_multiple_spaces():
    assert words_string("a   b    c") == ["a", "b", "c"]


def test_commas_without_spaces():
    assert words_string("a,b,c") == ["a", "b", "c"]


def test_commas_and_spaces_mixed():
    assert words_string("a, b ,c,  d") == ["a", "b", "c", "d"]


def test_leading_and_trailing_separators():
    assert words_string(", a, b , ") == ["a", "b"]


def test_consecutive_commas():
    assert words_string("a,,b,,,c") == ["a", "b", "c"]


def test_leading_whitespace():
    assert words_string("  foo bar") == ["foo", "bar"]


def test_trailing_whitespace():
    assert words_string("foo bar  ") == ["foo", "bar"]


def test_newline_and_tab_separators():
    assert words_string("a\tb\nc") == ["a", "b", "c"]


def test_punctuation_preserved():
    assert words_string("hello, world!") == ["hello", "world!"]


def test_single_comma_between_two_words():
    assert words_string("foo,bar") == ["foo", "bar"]
