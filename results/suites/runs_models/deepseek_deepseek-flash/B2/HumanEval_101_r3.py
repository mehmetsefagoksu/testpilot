from solution import *


def test_example_one():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_example_two():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


def test_empty_string():
    assert words_string("") == []


def test_only_spaces():
    assert words_string("   ") == []


def test_only_commas():
    assert words_string(",,,") == []


def test_commas_and_spaces():
    assert words_string(", , ") == []


def test_single_word():
    assert words_string("Hello") == ["Hello"]


def test_no_separator_whitespace_other():
    assert words_string("a\tb\nc") == ["a", "b", "c"]


def test_leading_trailing_commas():
    assert words_string(",one,two,") == ["one", "two"]


def test_multiple_commas_between_words():
    assert words_string("a,,b") == ["a", "b"]


def test_adjacent_commas_and_spaces():
    assert words_string("a, ,b") == ["a", "b"]


def test_whitespace_padding():
    assert words_string("  a  ,  b  ") == ["a", "b"]


def test_leading_and_trailing_spaces():
    assert words_string("  hello world  ") == ["hello", "world"]


def test_only_whitespace_plus_commas():
    assert words_string(" , , ") == []


def test_trailing_comma():
    assert words_string("a,") == ["a"]


def test_leading_comma():
    assert words_string(",a") == ["a"]


def test_word_with_internal_punctuation():
    assert words_string("hello! yes") == ["hello!", "yes"]


def test_multiple_spaces_between_words():
    assert words_string("a   b    c") == ["a", "b", "c"]
