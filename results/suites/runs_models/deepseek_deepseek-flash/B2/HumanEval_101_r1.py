from solution import *


def test_docstring_examples():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]
    assert words_string(
        "One, two, three, four, five, six"
    ) == ["One", "two", "three", "four", "five", "six"]


def test_empty_string():
    assert words_string("") == []


def test_single_word_no_separators():
    assert words_string("Hello") == ["Hello"]


def test_only_spaces():
    assert words_string("   ") == []


def test_only_commas():
    assert words_string(",,,") == []


def test_single_comma_separated_words():
    assert words_string("Hi,my,name") == ["Hi", "my", "name"]


def test_leading_and_trailing_commas():
    assert words_string(", a, b,") == ["a", "b"]


def test_multiple_spaces_and_commas():
    assert words_string("a  ,  b   c") == ["a", "b", "c"]


def test_spaces_only_separator():
    assert words_string("one two  three") == ["one", "two", "three"]
