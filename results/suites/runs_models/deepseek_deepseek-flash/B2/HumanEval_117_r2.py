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


def test_zero_consonants():
    assert select_words("aaa", 0) == ["aaa"]
    assert select_words("aeiou aei", 0) == ["aeiou", "aei"]


def test_all_consonants():
    assert select_words("bcdf wxyz", 4) == ["bcdf", "wxyz"]


def test_uppercase_consonants():
    assert select_words("BCDF bcd", 4) == ["BCDF"]
    assert select_words("BCDF", 4) == ["BCDF"]


def test_mixed_case_vowels_not_counted():
    assert select_words("AEIOU", 0) == ["AEIOU"]
    assert select_words("AEIOU", 5) == []


def test_single_word_matches():
    assert select_words("rhythm", 6) == ["rhythm"]


def test_single_word_no_match():
    assert select_words("rhythm", 5) == []


def test_multiple_spaces_between_words():
    assert select_words("Mary    had   a  little", 4) == ["little"]


def test_leading_and_trailing_spaces():
    assert select_words("  Mary had a little lamb  ", 3) == ["Mary", "lamb"]


def test_order_preserved():
    assert select_words("cat dog bat rat", 2) == ["cat", "dog", "bat", "rat"]


def test_n_larger_than_word_length():
    assert select_words("a b c", 5) == []
    assert select_words("hello", 100) == []


def test_y_is_consonant():
    assert select_words("yes", 2) == ["yes"]
