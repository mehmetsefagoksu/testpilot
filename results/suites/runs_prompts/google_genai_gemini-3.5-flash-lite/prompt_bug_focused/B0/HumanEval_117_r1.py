from solution import *

def test_empty_string():
    """Test that an empty string returns an empty list."""
    assert select_words("", 3) == []
    assert select_words("", 0) == []

def test_example_cases():
    """Test the examples provided in the docstring."""
    assert select_words("Mary had a little lamb", 4) == ["little"]
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]
    assert select_words("simple white space", 2) == []
    assert select_words("Hello world", 4) == ["world"]
    assert select_words("Uncle sam", 3) == ["Uncle"]

def test_no_words_match():
    """Test when no words match the exact consonant count."""
    assert select_words("aeiou AEIOU", 1) == []
    assert select_words("hello", 0) == []

def test_all_vowels():
    """Test words containing only vowels (0 consonants)."""
    assert select_words("a e i o u A E I O U", 0) == ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
    assert select_words("a ei ou", 0) == ["a", "ei", "ou"]

def test_all_consonants():
    """Test words containing only consonants."""
    assert select_words("bcd fgh", 3) == ["bcd", "fgh"]
    assert select_words("xyz", 3) == ["xyz"]

def test_mixed_case_consonants():
    """Test that consonant counting is case-insensitive for both vowels and consonants."""
    # 'Bcd' has 3 consonants (B, c, d)
    assert select_words("Bcd bCD bCd", 3) == ["Bcd", "bCD", "bCd"]
    # Vowels should be ignored regardless of case ('AEIOU')
    assert select_words("AEIOU", 0) == ["AEIOU"]

def test_extra_whitespace():
    """Test strings with multiple spaces between words or leading/trailing spaces."""
    assert select_words("   Mary   had   a   little   lamb   ", 3) == ["Mary", "lamb"]
    assert select_words("   ", 2) == []

def test_boundary_n_values():
    """Test n = 0, positive n, and n larger than any word length."""
    assert select_words("a b c", 0) == ["a"]
    assert select_words("a b c", 1) == ["b", "c"]
    assert select_words("hello", 10) == []

def test_single_letter_words():
    """Test behavior with single letter words (vowel vs consonant)."""
    assert select_words("a b c I o", 1) == ["b", "c", "I"]
    assert select_words("a b c I o", 0) == ["a", "o"]
