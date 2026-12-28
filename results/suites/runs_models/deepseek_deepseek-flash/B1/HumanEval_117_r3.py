from solution import *

def test_example_4():
    assert select_words("Mary had a little lamb", 4) == ["little"]

def test_example_3():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]

def test_example_spaces():
    assert select_words("simple white space", 2) == []

def test_example_hello():
    assert select_words("Hello world", 4) == ["world"]

def test_example_uncle():
    assert select_words("Uncle sam", 3) == ["Uncle"]

def test_empty_string():
    assert select_words("", 0) == []
    assert select_words("", 3) == []

def test_only_spaces():
    assert select_words("   ", 0) == []
    assert select_words("   ", 1) == []

def test_zero_consonants():
    assert select_words("a e i o u", 0) == ["a", "e", "i", "o", "u"]
    assert select_words("aeiou aie", 0) == ["aeiou", "aie"]

def test_single_word_match():
    assert select_words("rhythm", 6) == ["rhythm"]

def test_single_word_no_match():
    assert select_words("rhythm", 5) == []

def test_all_consonants_words():
    assert select_words("bcdfg aeiou zzz", 3) == ["zzz"]

def test_uppercase_vowels():
    assert select_words("AEIOU", 0) == ["AEIOU"]
    assert select_words("AEIOU", 5) == []

def test_mixed_case():
    assert select_words("BaNaNa", 3) == ["BaNaNa"]

def test_multiple_spaces_between_words():
    assert select_words("Mary   had   lamb", 3) == ["Mary", "lamb"]

def test_leading_trailing_spaces():
    assert select_words("  Mary had a little lamb  ", 4) == ["little"]

def test_preserves_order():
    assert select_words("bird fish cat dog", 3) == ["bird", "fish"]

def test_order_subset():
    assert select_words("aa cat bb dog", 2) == ["cat", "bb", "dog"]

def test_natural_large_n():
    assert select_words("abc def", 10) == []

def test_all_words_match():
    assert select_words("bcd fgh", 3) == ["bcd", "fgh"]
