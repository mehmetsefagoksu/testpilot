from solution import *


def test_example_one():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_example_two():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


def test_empty_string():
    assert words_string("") == []


def test_single_word():
    assert words_string("Hello") == ["Hello"]


def test_single_word_with_trailing_comma():
    assert words_string("Hello,") == ["Hello"]


def test_single_word_with_leading_comma():
    assert words_string(",Hello") == ["Hello"]


def test_multiple_spaces():
    assert words_string("Hello    world") == ["Hello", "world"]


def test_commas_only():
    assert words_string(",,") == []


def test_spaces_only():
    assert words_string("   ") == []


def test_mixed_commas_and_spaces():
    assert words_string("a, b,c ,d") == ["a", "b", "c", "d"]


def test_leading_and_trailing_whitespace():
    assert words_string("  Hello world  ") == ["Hello", "world"]


def test_tabs_and_newlines():
    assert words_string("Hello\tworld\nfoo") == ["Hello", "world", "foo"]


def test_consecutive_commas():
    assert words_string("a,,b") == ["a", "b"]


def test_comma_space_combination():
    assert words_string("a, b, c") == ["a", "b", "c"]


def test_single_comma():
    assert words_string(",") == []


def test_single_space():
    assert words_string(" ") == []


def test_punctuation_preserved():
    assert words_string("hello!, world?") == ["hello!", "world?"]


def test_numbers_as_words():
    assert words_string("1, 2, 3") == ["1", "2", "3"]
