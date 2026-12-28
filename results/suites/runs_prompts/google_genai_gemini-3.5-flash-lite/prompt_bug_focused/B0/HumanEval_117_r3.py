from solution import select_words

def test_empty_string():
    assert select_words("", 3) == []
    assert select_words("", 0) == []

def test_example_cases():
    assert select_words("Mary had a little lamb", 4) == ["little"]
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]
    assert select_words("simple white space", 2) == []
    assert select_words("Hello world", 4) == ["world"]
    assert select_words("Uncle sam", 3) == ["Uncle"]

def test_zero_consonants():
    # Words with only vowels
    assert select_words("a e i o u A E I O U", 0) == ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
    # Mixed words where some have 0 consonants
    assert select_words("a cat", 0) == ["a"]

def test_case_insensitivity_for_vowels():
    # Consonant count should ignore vowel case ('a', 'E', etc.)
    assert select_words("AEIOU aeiou", 0) == ["AEIOU", "aeiou"]
    # Consonants can also be mixed case, but the function counts non-vowels regardless of case
    assert select_words("BrRh", 3) == ["BrRh"]

def test_multiple_spaces():
    assert select_words("   Mary    had   ", 3) == ["Mary"]

def test_boundary_n_values():
    # n = 1
    assert select_words("to be or not to be", 1) == ["to", "be", "or", "to", "be"]
    # n greater than any word length
    assert select_words("cat", 5) == []
    # negative n (loop range(0, len(word)) won't match negative consonant counts)
    assert select_words("cat", -1) == []

def test_exact_match_and_off_by_one():
    # "dog" has 2 consonants (d, g)
    assert select_words("dog cat", 2) == ["dog", "cat"]
    assert select_words("dog cat", 1) == []
    assert select_words("dog cat", 3) == []
