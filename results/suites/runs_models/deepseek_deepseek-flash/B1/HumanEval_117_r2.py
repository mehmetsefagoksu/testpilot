import pytest
from solution import *


def test_docstring_examples():
    assert select_words("Mary had a little lamb", 4) == ["little"]
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]
    assert select_words("simple white space", 2) == []
    assert select_words("Hello world", 4) == ["world"]
    assert select_words("Uncle sam", 3) == ["Uncle"]


def test_empty_string():
    assert select_words("", 0) == []
    assert select_words("", 1) == []
    assert select_words("", 5) == []


def test_only_spaces():
    assert select_words("   ", 0) == []
    assert select_words("     ", 1) == []


def test_single_word_zero_consonants():
    assert select_words("aeiou", 0) == ["aeiou"]
    assert select_words("AEIOU", 0) == ["AEIOU"]
    assert select_words("a", 0) == ["a"]


def test_zero_goal_mixed_words():
    assert select_words("a b c", 0) == ["a"]
    # "out" has one consonant ('t')
    assert select_words("hi oe out", 0) == ["oe"]
    assert select_words("hi oe out", 1) == ["hi", "out"]
    assert select_words("Hello world", 0) == []


def test_case_insensitivity_of_vowels():
    # 'A' and 'E' are vowels, so "AEIOU" has 0 consonants
    assert select_words("AEIOU", 1) == []
    # "Apple" -> p, p, l = 3 consonants
    assert select_words("Apple", 3) == ["Apple"]
    assert select_words("Apple", 2) == []
    assert select_words("EArth", 3) == ["EArth"]
    assert select_words("BLUE", 2) == ["BLUE"]


def test_all_consonants_word():
    assert select_words("rhythm", 6) == ["rhythm"]
    assert select_words("rhythm", 5) == []
    assert select_words("xyz", 3) == ["xyz"]


def test_n_larger_than_any_word():
    assert select_words("Mary had a little lamb", 100) == []
    assert select_words("a b c", 1) == ["b", "c"]


def test_n_negative():
    assert select_words("Mary had a little lamb", -1) == []
    assert select_words("", -1) == []


def test_multiple_spaces_between_words():
    assert select_words("Mary   had   a   little   lamb", 4) == ["little"]
    assert select_words("  Mary had  ", 3) == ["Mary"]


def test_leading_and_trailing_spaces():
    assert select_words("  Hello world  ", 4) == ["world"]
    assert select_words(" a ", 0) == ["a"]


def test_preserves_original_order():
    # "cat" and "had" each have 2 consonants
    assert select_words("lamb Mary cat little had a", 3) == ["lamb", "Mary"]
    assert select_words("lamb Mary cat little had a", 2) == ["cat", "had"]
    # "bird" and "fish" have 3 consonants, "cat" and "dog" have 2
    assert select_words("bird cat dog fish", 3) == ["bird", "fish"]
    assert select_words("bird cat dog fish", 2) == ["cat", "dog"]


def test_preserves_original_capitalization():
    assert select_words("MARY Had A little LAMB", 3) == ["MARY", "LAMB"]
    assert select_words("MARY Had A little LAMB", 4) == ["little"]
    assert select_words("MARY Had A little LAMB", 2) == ["Had"]


def test_single_letter_words():
    assert select_words("b a c e", 1) == ["b", "c"]
    assert select_words("b a c e", 0) == ["a", "e"]
    assert select_words("b a c e", 2) == []


def test_y_is_consonant():
    # 'y' counts as a consonant in this implementation
    assert select_words("yes", 2) == ["yes"]
    assert select_words("sky", 3) == ["sky"]
    assert select_words("boy", 2) == ["boy"]


def test_result_is_new_list_each_call():
    first = select_words("Mary had a little lamb", 3)
    first.append("extra")
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


def test_no_matches_returns_empty_list():
    assert select_words("Hello world", 2) == []
    assert select_words("a e i o u", 1) == []


def test_mixed_vowel_and_case_words():
    assert select_words("aAeEiIoOuU", 0) == ["aAeEiIoOuU"]
    assert select_words("aAeEiIoOuU", 1) == []


def test_repeated_words_all_returned():
    assert select_words("lamb lamb little little", 3) == ["lamb", "lamb"]
    assert select_words("lamb lamb little little", 4) == ["little", "little"]
