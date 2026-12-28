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

def test_vowels_only():
    assert select_words("a e i o u A E I O U", 0) == ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
    assert select_words("aeiou", 1) == []

def test_consonants_only():
    assert select_words("bcd fgh", 3) == ["bcd", "fgh"]

def test_case_insensitivity():
    assert select_words("AEIOU bcd", 0) == ["AEIOU"]
    assert select_words("bCdEf", 4) == ["bCdEf"]
