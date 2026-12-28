from solution import select_words

def test_empty_string():
    """Test that an empty string returns an empty list regardless of n."""
    assert select_words("", 3) == []
    assert select_words("", 0) == []

def test_example_cases():
    """Test the examples provided in the docstring."""
    assert select_words("Mary had a little lamb", 4) == ["little"]
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]
    assert select_words("simple white space", 2) == []
    assert select_words("Hello world", 4) == ["world"]
    assert select_words("Uncle sam", 3) == ["Uncle"]

def test_case_insensitivity():
    """Test that vowels and consonants are counted correctly regardless of letter case."""
    # 'AEIOU' and 'aeiou' should be treated as vowels.
    # "AaEeIiOoUu" has 0 consonants.
    assert select_words("AaEeIiOoUu", 0) == ["AaEeIiOoUu"]
    # "bcdfghjklmnpqrstvwxyz" has 21 consonants
    assert select_words("BCDFG bcdfg", 5) == ["BCDFG", "bcdfg"]

def test_zero_consonants():
    """Test words containing zero consonants (purely vowels)."""
    assert select_words("a e i o u ai ou", 0) == ["a", "e", "i", "o", "u", "ai", "ou"]
    assert select_words("a e i o u", 1) == []

def test_multiple_spaces():
    """Test handling of multiple spaces between words (split behavior)."""
    assert select_words("Mary    had   a  little   lamb", 3) == ["Mary", "lamb"]

def test_boundaries_around_n():
    """Test words with n-1, n, and n+1 consonants to catch off-by-one errors."""
    # Target n = 3 consonants.
    # "cat" has 2 consonants ('c', 't') -> len("cat") - 1 vowel = 2
    # "cart" has 3 consonants ('c', 'r', 't') -> 3
    # "crat" has 3 consonants ('c', 'r', 't') -> 3
    # "craft" has 4 consonants ('c', 'r', 'f', 't') -> 4
    text = "cat cart craft"
    assert select_words(text, 3) == ["cart", "craft"]
    assert select_words(text, 2) == ["cat"]
    assert select_words(text, 4) == ["craft"]
    assert select_words(text, 1) == []
    assert select_words(text, 5) == []

def test_single_letter_words():
    """Test words consisting of a single letter (vowel vs consonant)."""
    assert select_words("a b c", 1) == ["b", "c"]
    assert select_words("a b c", 0) == ["a"]

def test_no_matching_words():
    """Test when no words match the exact consonant count."""
    assert select_words("hello world", 0) == []
    assert select_words("hello world", 10) == []
