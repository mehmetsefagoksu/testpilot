import pytest
from solution import words_in_sentence


def test_words_in_sentence_example_1():
    sentence = "This is a test"
    # Word lengths: This (4 - composite), is (2 - prime), a (1 - not prime), test (4 - composite)
    assert words_in_sentence(sentence) == "is"


def test_words_in_sentence_example_2():
    sentence = "lets go for swimming"
    # Word lengths: 
    # lets (4 - composite)
    # go (2 - prime)
    # for (3 - prime)
    # swimming (8 - composite)
    assert words_in_sentence(sentence) == "go for"


def test_words_in_sentence_various_lengths():
    # Length 2: 'is' (prime)
    # Length 3: 'cat' (prime)
    # Length 4: 'dogs' (composite)
    # Length 5: 'apple' (prime)
    # Length 7: 'banana' (6 - composite), let's use 'gorilla' (7 - prime)
    sentence = "is cat dogs apple gorilla"
    # Expected: "is cat apple gorilla"
    assert words_in_sentence(sentence) == "is cat apple gorilla"


def test_words_in_sentence_no_prime_lengths():
    sentence = "a I" # 'a' length 1 (not prime in this logic? Wait: len=1 sets flg=1, but wait! Let's check logic for len=1: flg=1, range(2,1) doesn't run, then `if flg == 0 or len(word) == 2:` is False for len=1. So len=1 is correctly excluded).
    # Let's test with words of length 1, 4, 6
    sentence = "I do run" # 'I' (1), 'do' (2), 'run' (3) -> 'do run'
    assert words_in_sentence(sentence) == "do run"


def test_words_in_sentence_single_word_prime():
    assert words_in_sentence("it") == "it"
    assert words_in_sentence("python") == ""


def test_words_in_sentence_edge_case_length_two():
    # Length 2 is explicitly handled by `len(word) == 2` in the code
    assert words_in_sentence("go") == "go"
    assert words_in_sentence("to") == "to"
