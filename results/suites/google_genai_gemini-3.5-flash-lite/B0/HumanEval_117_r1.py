from solution import select_words

def test_example_1():
    assert select_words("Mary had a little lamb", 4) == ["little"]

def test_example_2():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]

def test_example_3():
    assert select_words("simple white space", 2) == []

def test_example_4():
    assert select_words("Hello world", 4) == ["world"]

def test_example_5():
    assert select_words("Uncle sam", 3) == ["Uncle"]

def test_empty_string():
    assert select_words("", 3) == []

def test_only_spaces():
    assert select_words("     ", 2) == []

def test_zero_consonants():
    # Words with only vowels
    assert select_words("a e i o u aeio", 0) == ["a", "e", "i", "o", "u", "aeio"]

def test_case_insensitivity():
    # Consonants check is case-insensitive, vowels in list are lowercase
    assert select_words("AEIOU bcdf", 0) == ["AEIOU"]
    assert select_words("AEIOU bcdf", 4) == ["bcdf"]

def test_multiple_words_matching():
    assert select_words("cat dog bat", 2) == ["cat", "dog", "bat"]

def test_no_matching_words():
    assert select_words("hello world", 10) == []
