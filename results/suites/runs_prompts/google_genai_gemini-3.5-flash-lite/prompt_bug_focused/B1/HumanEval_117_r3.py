from solution import select_words

def test_examples():
    assert select_words("Mary had a little lamb", 4) == ["little"]
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]
    assert select_words("simple white space", 2) == []
    assert select_words("Hello world", 4) == ["world"]
    assert select_words("Uncle sam", 3) == ["Uncle"]

def test_empty_string():
    assert select_words("", 3) == []
    assert select_words("   ", 0) == []

def test_vowels_and_consonants_case_insensitivity():
    assert select_words("AEIOU aeiou", 0) == ["AEIOU", "aeiou"]
    assert select_words("BCDFG bcdfg", 5) == ["BCDFG", "bcdfg"]

def test_zero_consonants():
    assert select_words("a e i o u", 0) == ["a", "e", "i", "o", "u"]
    assert select_words("a cat", 0) == ["a"]

def test_multiple_spaces():
    assert select_words("Hello   world", 4) == ["world"]
