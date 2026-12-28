from solution import *

def test_example1():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]

def test_example2():
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_empty():
    assert words_string("") == []

def test_single_word():
    assert words_string("Hello") == ["Hello"]

def test_single_word_with_comma():
    assert words_string("Hello,") == ["Hello"]

def test_only_spaces():
    assert words_string("   ") == []

def test_only_commas():
    assert words_string(",,,") == []

def test_no_spaces():
    assert words_string("a,b,c") == ["a", "b", "c"]

def test_multiple_spaces():
    assert words_string("a   b    c") == ["a", "b", "c"]

def test_leading_trailing_spaces():
    assert words_string("  a b  ") == ["a", "b"]

def test_mixed_separators():
    assert words_string("a, b,c  d,  e") == ["a", "b", "c", "d", "e"]

def test_numbers():
    assert words_string("1, 2, 3") == ["1", "2", "3"]

def test_trailing_comma():
    assert words_string("a, b, ") == ["a", "b"]

def test_whitespace_tabs_newlines():
    assert words_string("a\tb\nc") == ["a", "b", "c"]

def test_punctuation_preserved():
    assert words_string("a.b, c!d") == ["a.b", "c!d"]
