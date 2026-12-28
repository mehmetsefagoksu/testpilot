from solution import select_words

def test_examples():
    assert select_words("Mary had a little lamb", 4) == ["little"]
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]
    assert select_words("simple white space", 2) == []
    assert select_words("Hello world", 4) == ["world"]
    assert select_words("Uncle sam", 3) == ["Uncle"]

def test_empty_string():
    assert select_words("", 3) == []
    assert select_words("", 0) == []

def test_whitespace_only():
    assert select_words("   ", 2) == []

def test_zero_consonants():
    assert select_words("a e i o u", 0) == ["a", "e", "i", "o", "u"]
    assert select_words("aeiou AEIOU", 0) == ["aeiou", "AEIOU"]

def test_mixed_case():
    assert select_words("AEIOU bcdfgh", 6) == ["bcdfgh"]
    assert select_words("AbCdEf", 4) == ["AbCdEf"]
