from solution import *


def test_docstring_example_1():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_docstring_example_2():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


def test_empty_string():
    assert words_string("") == []


def test_single_word():
    assert words_string("Hello") == ["Hello"]


def test_comma_only_separator():
    assert words_string("a,b,c") == ["a", "b", "c"]


def test_space_only_separator():
    assert words_string("a b c") == ["a", "b", "c"]


def test_mixed_separators():
    assert words_string("a, b,c d") == ["a", "b", "c", "d"]


def test_comma_without_space():
    assert words_string("Hi,my,name,is,John") == ["Hi", "my", "name", "is", "John"]


def test_multiple_spaces():
    assert words_string("a   b    c") == ["a", "b", "c"]


def test_leading_and_trailing_spaces():
    assert words_string("  a b  ") == ["a", "b"]


def test_leading_and_trailing_commas():
    assert words_string(",a,b,") == ["a", "b"]


def test_only_spaces():
    assert words_string("   ") == []


def test_only_commas():
    assert words_string(",,,") == []


def test_consecutive_commas():
    assert words_string("a,,,b") == ["a", "b"]


def test_comma_space_combinations():
    assert words_string("a , b ,c") == ["a", "b", "c"]


def test_single_character():
    assert words_string("x") == ["x"]


def test_single_comma():
    assert words_string(",") == []


def test_single_space():
    assert words_string(" ") == []


def test_words_with_digits_and_punctuation():
    assert words_string("Hello, world! 123") == ["Hello", "world!", "123"]


def test_tabs_are_whitespace():
    assert words_string("a\tb c") == ["a", "b", "c"]


def test_returns_list_type():
    result = words_string("a, b")
    assert isinstance(result, list)
    assert all(isinstance(w, str) for w in result)


def test_input_not_mutated_and_repeatable():
    s = "Hi, my name is John"
    assert words_string(s) == words_string(s) == ["Hi", "my", "name", "is", "John"]
    assert s == "Hi, my name is John"


def test_long_word_list():
    s = ", ".join(str(i) for i in range(10))
    assert words_string(s) == [str(i) for i in range(10)]
