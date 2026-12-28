from solution import *


def test_docstring_example_one():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_docstring_example_two():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


def test_empty_string_returns_empty_list():
    assert words_string("") == []


def test_single_word_no_separators():
    assert words_string("Hello") == ["Hello"]


def test_space_separated_only():
    assert words_string("a b c") == ["a", "b", "c"]


def test_comma_separated_only():
    assert words_string("a,b,c") == ["a", "b", "c"]


def test_mixed_separators():
    assert words_string("a, b,c d") == ["a", "b", "c", "d"]


def test_commas_without_spaces():
    assert words_string("Hi,my,name,is,John") == ["Hi", "my", "name", "is", "John"]


def test_leading_and_trailing_spaces():
    assert words_string("  a b  ") == ["a", "b"]


def test_leading_and_trailing_commas():
    assert words_string(",a,b,") == ["a", "b"]


def test_multiple_consecutive_spaces():
    assert words_string("a   b") == ["a", "b"]


def test_multiple_consecutive_commas():
    assert words_string("a,,,b") == ["a", "b"]


def test_whitespace_only_returns_empty_list():
    assert words_string("   ") == []


def test_commas_only_returns_empty_list():
    assert words_string(",,,") == []


def test_mixed_whitespace_and_commas_only():
    assert words_string(" , , ") == []


def test_tabs_and_newlines_act_as_separators():
    assert words_string("a\tb\nc") == ["a", "b", "c"]


def test_words_with_punctuation_preserved():
    assert words_string("John's, dog. is, here!") == ["John's", "dog.", "is", "here!"]


def test_numbers_preserved_as_strings():
    assert words_string("1, 2, 3") == ["1", "2", "3"]


def test_result_is_a_list():
    assert isinstance(words_string("a, b"), list)


def test_single_comma_returns_empty_list():
    assert words_string(",") == []


def test_single_space_returns_empty_list():
    assert words_string(" ") == []


def test_long_sentence():
    s = "alpha,beta gamma,delta epsilon,zeta"
    assert words_string(s) == ["alpha", "beta", "gamma", "delta", "epsilon", "zeta"]
