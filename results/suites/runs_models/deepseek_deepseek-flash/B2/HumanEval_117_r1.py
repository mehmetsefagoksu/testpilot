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


def test_zero_consonants():
    assert select_words("aeiou AEIOU", 0) == ["aeiou", "AEIOU"]
    assert select_words("a", 0) == ["a"]


def test_single_word_matching():
    assert select_words("rhythm", 6) == ["rhythm"]
    assert select_words("cat", 2) == ["cat"]


def test_single_word_not_matching():
    assert select_words("cat", 1) == []
    assert select_words("rhythm", 0) == []


def test_order_preserved():
    assert select_words("b c d", 1) == ["b", "c", "d"]


def test_case_insensitive_vowels():
    assert select_words("AEIOU", 0) == ["AEIOU"]
    assert select_words("aEiOu", 0) == ["aEiOu"]
    assert select_words("BcDfG", 5) == ["BcDfG"]


def test_multiple_spaces_between_words():
    assert select_words("Mary   had    a little lamb", 4) == ["little"]
    assert select_words("  Mary  lamb ", 3) == ["Mary", "lamb"]


def test_all_words_match():
    assert select_words("bb cc dd", 2) == ["bb", "cc", "dd"]


def test_no_words_match():
    assert select_words("hello there", 5) == []
    assert select_words("hello there", -1) == []


def test_n_larger_than_any_word():
    assert select_words("hi there", 100) == []


def test_single_letters():
    assert select_words("a b c", 1) == ["b", "c"]
    assert select_words("a b c", 0) == ["a"]
