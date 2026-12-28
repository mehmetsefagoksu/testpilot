from solution import *


def test_example_four_consonants():
    assert select_words("Mary had a little lamb", 4) == ["little"]


def test_example_three_consonants():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


def test_example_two_consonants_no_match():
    assert select_words("simple white space", 2) == []


def test_example_world():
    assert select_words("Hello world", 4) == ["world"]


def test_example_uncle_sam():
    assert select_words("Uncle sam", 3) == ["Uncle"]


def test_empty_string():
    assert select_words("", 0) == []


def test_empty_string_with_positive_n():
    assert select_words("", 3) == []


def test_only_spaces():
    assert select_words("   ", 0) == []


def test_zero_consonants_vowel_words():
    result = select_words("aeiou AEIOU aeiou", 0)
    assert result == ["aeiou", "AEIOU", "aeiou"]


def test_zero_consonants_mixed():
    assert select_words("day I out ear", 0) == ["I", "out", "ear"]


def test_single_vowel_word_no_match_for_one_consonant():
    assert select_words("a", 1) == []


def test_single_consonant_word():
    assert select_words("b", 1) == ["b"]


def test_single_consonant_word_case_insensitive():
    assert select_words("B", 1) == ["B"]


def test_uppercase_vowels_are_not_consonants():
    assert select_words("AEIOU", 1) == []
    assert select_words("AEIOU", 0) == ["AEIOU"]


def test_mixed_case_words():
    assert select_words("Apple banana CHERRY", 2) == ["Apple", "banana"]


def test_preserves_order_and_case():
    assert select_words("cat dog bat", 2) == ["cat", "dog", "bat"]


def test_no_matches():
    assert select_words("hello world", 5) == []


def test_multiple_spaces_between_words():
    assert select_words("  Mary   had    a   little   lamb  ", 4) == ["little"]


def test_leading_and_trailing_spaces():
    assert select_words("  hello  ", 3) == ["hello"]


def test_negative_n_returns_empty():
    assert select_words("Mary had a little lamb", -1) == []


def test_large_n_returns_empty():
    assert select_words("Mary had a little lamb", 100) == []


def test_all_consonant_word():
    assert select_words("rhythm", 6) == ["rhythm"]


def test_words_with_different_consonant_counts():
    s = "a bb ccc dddd"
    assert select_words(s, 0) == ["a"]
    assert select_words(s, 1) == ["bb"]
    assert select_words(s, 2) == ["ccc"]
    assert select_words(s, 3) == ["dddd"]
    assert select_words(s, 4) == []


def test_consonants_include_y():
    assert select_words("yes", 2) == ["yes"]
    assert select_words("yes", 1) == []


def test_tabs_and_newlines_treated_as_whitespace():
    assert select_words("Mary\thad\na little", 4) == ["little"]
