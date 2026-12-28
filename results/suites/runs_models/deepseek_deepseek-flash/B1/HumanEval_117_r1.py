from solution import *


def test_docstring_examples():
    assert select_words("Mary had a little lamb", 4) == ["little"]
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]
    assert select_words("simple white space", 2) == []
    assert select_words("Hello world", 4) == ["world"]
    assert select_words("Uncle sam", 3) == ["Uncle"]


def test_empty_string():
    assert select_words("", 0) == []
    assert select_words("", 3) == []


def test_whitespace_only():
    assert select_words("   ", 0) == []
    assert select_words("   \t  ", 1) == []


def test_zero_consonants():
    assert select_words("a", 0) == ["a"]
    assert select_words("aeiou", 0) == ["aeiou"]
    assert select_words("a e i o u", 0) == ["a", "e", "i", "o", "u"]


def test_uppercase_vowels():
    assert select_words("A", 0) == ["A"]
    assert select_words("AEIOU", 0) == ["AEIOU"]
    assert select_words("AEIOU AEIOU", 0) == ["AEIOU", "AEIOU"]


def test_mixed_case_vowels():
    assert select_words("aEiOu", 0) == ["aEiOu"]
    assert select_words("Banana", 3) == ["Banana"]


def test_single_consonant_word():
    assert select_words("b", 1) == ["b"]
    assert select_words("b c d", 1) == ["b", "c", "d"]


def test_all_consonants():
    assert select_words("bcdfg", 5) == ["bcdfg"]
    assert select_words("bcdfg", 0) == []
    assert select_words("BCD", 3) == ["BCD"]


def test_order_preserved():
    assert select_words("cat cot cut", 2) == ["cat", "cot", "cut"]
    assert select_words("xx yy zz", 2) == ["xx", "yy", "zz"]


def test_no_matches():
    assert select_words("hello world", 10) == []
    assert select_words("hello world", 0) == []


def test_multiple_spaces_between_words():
    assert select_words("Mary   had    a", 2) == ["had"]
    assert select_words("  cat  dog  ", 3) == []


def test_leading_and_trailing_spaces():
    assert select_words("  a  ", 0) == ["a"]
    assert select_words("  cat  ", 2) == ["cat"]
    assert select_words(" ", 1) == []


def test_only_vowel_words_excluded_from_nonzero():
    assert select_words("aaa bbb", 3) == ["bbb"]
    assert select_words("aaa bbb", 0) == ["aaa"]


def test_case_insensitive_counting():
    assert select_words("LITTLE", 4) == ["LITTLE"]
    assert select_words("Little", 4) == ["Little"]
    assert select_words("GYM", 3) == ["GYM"]


def test_long_word_with_vowels_everywhere():
    assert select_words("education", 4) == ["education"]
    assert select_words("education", 5) == []


def test_single_letter_word():
    assert select_words("I", 0) == ["I"]
    assert select_words("x", 0) == []
    assert select_words("x", 1) == ["x"]


def test_repeated_words():
    assert select_words("cat cat cat", 2) == ["cat", "cat", "cat"]
    assert select_words("dog dog", 2) == ["dog", "dog"]


def test_returns_list_type():
    result = select_words("hello world", 3)
    assert isinstance(result, list)
    assert result == ["hello"]


def test_words_with_mixed_vowel_consonant():
    assert select_words("banana", 3) == ["banana"]
    assert select_words("banana", 2) == []
    assert select_words("apple", 3) == ["apple"]
    assert select_words("orange", 3) == ["orange"]
    assert select_words("orange", 2) == []
