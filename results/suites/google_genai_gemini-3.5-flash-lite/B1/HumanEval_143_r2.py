from solution import words_in_sentence

def test_example_1():
    assert words_in_sentence("This is a test") == "is"

def test_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"

def test_single_word_prime_length():
    # length 3 is prime
    assert words_in_sentence("cat") == "cat"

def test_single_word_non_prime_length():
    # length 4 is not prime
    assert words_in_sentence("test") == ""

def test_single_word_length_two():
    # length 2 is prime (explicitly handled in the code via `len(word) == 2`)
    assert words_in_sentence("hi") == "hi"

def test_single_word_length_one():
    # length 1 is not prime (flg = 1 for len 1)
    assert words_in_sentence("a") == ""

def test_multiple_spaces_and_various_lengths():
    # "a" (1 - no), "to" (2 - yes), "be" (2 - yes), "or" (2 - yes), "not" (3 - yes), "to" (2 - yes)
    # lengths: a(1), to(2), be(2), or(2), not(3), to(2) -> prime lengths are 2, 3
    assert words_in_sentence("a to be or not to") == "to be or not to"
