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
    # 'a' and 'e' have 0 consonants
    assert select_words("a e i o u ae", 0) == ["a", "e", "i", "o", "u", "ae"]

def test_select_words_case_insensitivity():
    # 'AEIOU' should be treated as vowels, so 'bcdfgh' etc. are consonants
    assert select_words("AEIOU BCDFG", 5) == ["BCDFG"]

def test_select_words_multiple_matching_words():
    assert select_words("cat dog bat", 2) == ["cat", "dog", "bat"]
