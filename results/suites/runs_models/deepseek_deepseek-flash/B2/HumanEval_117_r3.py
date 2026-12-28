from solution import *


def test_examples_from_docstring():
    assert select_words("Mary had a little lamb", 4) == ["little"]
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]
    assert select_words("simple white space", 2) == []
    assert select_words("Hello world", 4) == ["world"]
    assert select_words("Uncle sam", 3) == ["Uncle"]


def test_empty_string():
    assert select_words("", 0) == []
    assert select_words("", 3) == []


def test_single_word_exact_match():
    assert select_words("lamb", 3) == ["lamb"]


def test_single_word_no_match():
    assert select_words("lamb", 4) == []


def test_zero_consonants():
    assert select_words("aeiou", 0) == ["aeiou"]
    assert select_words("aeiou aeio", 0) == ["aeiou", "aeio"]
    assert select_words("aeiou", 1) == []


def test_all_consonants():
    assert select_words("rhythm", 6) == ["rhythm"]
    assert select_words("bcd", 3) == ["bcd"]


def test_multiple_matches_preserve_order():
    assert select_words("cdt fgh jkl", 3) == ["cdt", "fgh", "jkl"]
    assert select_words("jkl fgh cdt", 3) == ["jkl", "fgh", "cdt"]


def test_uppercase_and_lowercase_vowels():
    assert select_words("AEIOU", 0) == ["AEIOU"]
    assert select_words("AbCdE", 3) == ["AbCdE"]
    assert select_words("AbCdE", 0) == []


def test_mixed_case_vowel_detection():
    assert select_words("LAMP", 3) == ["LAMP"]
    assert select_words("LamP", 3) == ["LamP"]


def test_multiple_spaces_are_ignored():
    assert select_words("  Mary   had  ", 3) == ["Mary"]


def test_only_spaces():
    assert select_words("   ", 0) == []
    assert select_words("   ", 3) == []


def test_no_word_has_enough_consonants():
    assert select_words("a b c", 5) == []


def test_case_vowel_check_is_case_insensitive():
    assert select_words("Hello", 3) == ["Hello"]
    assert select_words("hellO", 3) == ["hellO"]
    assert select_words("OLLEH", 3) == ["OLLEH"]
