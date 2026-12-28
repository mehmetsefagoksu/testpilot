from solution import select_words

def test_examples():
    assert select_words("Mary had a little lamb", 4) == ["little"]
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]
    assert select_words("simple white space", 2) == []
    assert select_words("Hello world", 4) == ["world"]
    assert select_words("Uncle sam", 3) == ["Uncle"]

def test_empty_string():
    assert select_words("", 3) == []

def test_whitespace_string():
    assert select_words("   ", 2) == []

def test_vowels_and_consonants_case_insensitivity():
    # 'AEIOU' and 'aeiou' should be counted as vowels
    assert select_words("AEIOU aeiou", 0) == ["AEIOU", "aeiou"]
    assert select_words("Bcdfgh", 6) == ["Bcdfgh"]
