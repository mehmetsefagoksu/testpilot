from solution import select_words

def test_select_words_example_1():
    assert select_words("Mary had a little lamb", 4) == ["little"]

def test_select_words_example_2():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]

def test_select_words_example_3():
    assert select_words("simple white space", 2) == []

def test_select_words_example_4():
    assert select_words("Hello world", 4) == ["world"]

def test_select_words_example_5():
    assert select_words("Uncle sam", 3) == ["Uncle"]

def test_select_words_empty_string():
    assert select_words("", 3) == []

def test_select_words_only_spaces():
    assert select_words("   ", 2) == []

def test_select_words_zero_consonants():
    # 'a', 'e', 'i', 'o', 'u' are vowels. 'a' has 0 consonants.
    assert select_words("a e i o u", 0) == ["a", "e", "i", "o", "u"]

def test_select_words_mixed_case():
    # Consonant count is case-insensitive ('B' is a consonant)
    assert select_words("Banana apple", 3) == ["Banana"]

def test_select_words_multiple_matching_words():
    assert select_words("cat dog bat", 2) == ["cat", "dog", "bat"]

def test_select_words_no_matching_words():
    assert select_words("hello world", 10) == []
