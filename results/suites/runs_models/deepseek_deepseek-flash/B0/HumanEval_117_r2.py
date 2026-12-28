from solution import select_words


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


def test_single_word_matching():
    assert select_words("cat", 2) == ["cat"]
    assert select_words("cat", 0) == []
    assert select_words("cat", 1) == []


def test_n_zero_selects_vowel_only_words():
    assert select_words("aeiou aei", 0) == ["aeiou", "aei"]
    assert select_words("a b c", 0) == ["a"]


def test_case_insensitivity_of_vowels():
    assert select_words("AEIOU", 0) == ["AEIOU"]
    assert select_words("Apple", 2) == ["Apple"]
    assert select_words("BANANA", 3) == ["BANANA"]


def test_preserves_original_order():
    assert select_words("bad bed bid bod bud", 2) == ["bad", "bed", "bid", "bod", "bud"]


def test_multiple_words_same_count():
    assert select_words("abc def ghi", 1) == ["abc"]
    assert select_words("aa bb cc", 0) == ["aa"]


def test_large_consonant_count_no_match():
    assert select_words("Hello world", 10) == []
    assert select_words("abc", 100) == []


def test_single_character_words():
    assert select_words("a b c", 0) == ["a"]
    assert select_words("a b c", 1) == ["b", "c"]


def test_mixed_spacing_and_case():
    assert select_words("  Mary   had  a little lamb  ", 4) == ["little"]
    assert select_words("  Mary   had  a little lamb  ", 3) == ["Mary", "lamb"]


def test_word_with_all_consonants():
    assert select_words("rhythm", 6) == ["rhythm"]
    assert select_words("rhythm", 0) == []


def test_uppercase_vowels_not_counted_as_consonants():
    assert select_words("A E I O U", 0) == ["A", "E", "I", "O", "U"]
    assert select_words("A E I O U", 1) == []
