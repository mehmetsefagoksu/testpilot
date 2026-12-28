from solution import select_words

def test_examples():
    assert select_words("Mary had a little lamb", 4) == ["little"]
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]
    assert select_words("simple white space", 2) == []
    assert select_words("Hello world", 4) == ["world"]
    assert select_words("Uncle sam", 3) == ["Uncle"]

def test_empty_string():
    assert select_words("", 3) == []

def test_no_match():
    assert select_words("aeiou AEIOU", 1) == []

def test_zero_consonants():
    assert select_words("a e i o u a e i o u", 0) == ["a", "e", "i", "o", "u", "a", "e", "i", "o", "u"]

def test_multiple_spaces():
    assert select_words("   Mary    had   ", 3) == ["Mary"]

def test_consonant_count():
    assert select_words("bcdfgh", 6) == ["bcdfgh"]
