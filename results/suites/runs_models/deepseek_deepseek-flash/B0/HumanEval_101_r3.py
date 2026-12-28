from solution import *


def test_docstring_examples():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


def test_empty_string():
    assert words_string("") == []


def test_single_word():
    assert words_string("Hello") == ["Hello"]


def test_spaces_only():
    assert words_string("   ") == []


def test_commas_only():
    assert words_string(",,,") == []


def test_mixed_whitespace_only():
    assert words_string(" , , ") == []


def test_leading_and_trailing_spaces():
    assert words_string("  hello world  ") == ["hello", "world"]


def test_leading_and_trailing_commas():
    assert words_string(",hello,world,") == ["hello", "world"]


def test_commas_without_spaces():
    assert words_string("a,b,c") == ["a", "b", "c"]


def test_consecutive_commas():
    assert words_string("a,,b,,,c") == ["a", "b", "c"]


def test_commas_and_spaces_combined():
    assert words_string(" a , b ,c,  d ") == ["a", "b", "c", "d"]


def test_tabs_and_newlines():
    assert words_string("a\tb\nc") == ["a", "b", "c"]


def test_words_with_punctuation_preserved():
    assert words_string("hello! world?") == ["hello!", "world?"]


def test_numbers_as_words():
    assert words_string("1, 2 3") == ["1", "2", "3"]


def test_single_character_inputs():
    assert words_string("a") == ["a"]
    assert words_string(",") == []
    assert words_string(" ") == []


def test_only_one_separator_between_words_variety():
    assert words_string("one, two,three four") == ["one", "two", "three", "four"]
