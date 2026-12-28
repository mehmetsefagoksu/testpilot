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


def test_only_spaces():
    assert select_words("   ", 0) == []
    assert select_words("   ", 1) == []


def test_word_with_zero_consonants():
    assert select_words("aeiou", 0) == ["aeiou"]
    assert select_words("aeiou", 1) == []
    assert select_words("a e i o u", 0) == ["a", "e", "i", "o", "u"]


def test_single_word():
    assert select_words("rhythm", 6) == ["rhythm"]
    assert select_words("rhythm", 0) == []
    assert select_words("hello", 3) == ["hello"]
    assert select_words("hello", 2) == []


def test_case_insensitivity():
    assert select_words("AEIOU", 0) == ["AEIOU"]
    assert select_words("AbCd", 4) == ["AbCd"]
    assert select_words("AbCd", 0) == []


def test_leading_trailing_and_multiple_spaces():
    assert select_words("  Mary   had  a little lamb  ", 4) == ["little"]
    assert select_words("   hello   ", 3) == ["hello"]


def test_preserves_order_and_original_case():
    result = select_words("Lamb mary", 3)
    assert result == ["Lamb", "mary"]
    assert select_words("World Hello", 4) == ["World", "Hello"]


def test_natural_number_zero():
    assert select_words("ae aeiou", 0) == ["ae", "aeiou"]
    assert select_words("hello world", 0) == []


def test_no_matching_words():
    assert select_words("apple banana cherry", 10) == []
    assert select_words("the cat", 5) == []


def test_all_words_match():
    assert select_words("cat dog", 2) == ["cat", "dog"]
    assert select_words("a e i o u", 0) == ["a", "e", "i", "o", "u"]


def test_single_letter_words():
    assert select_words("a b c", 0) == ["a"]
    assert select_words("a b c", 1) == ["b", "c"]


def test_mixed_consonant_counts():
    assert select_words("a bb ccc dddd", 2) == ["ccc", "dddd"] or select_words("a bb ccc dddd", 2) == ["bb"]
    assert select_words("aa bb cc", 2) == ["bb", "cc"]
    assert select_words("aa bb cc", 0) == ["aa"]
