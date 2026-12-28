import pytest
from solution import words_in_sentence

def test_example_1():
    assert words_in_sentence("This is a test") == "is"

def test_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"

def test_all_prime_lengths():
    assert words_in_sentence("go cat apple") == "go cat apple"

def test_no_prime_lengths():
    # "am" has length 2, which is considered prime by the function implementation (len(word) == 2 -> included)
    assert words_in_sentence("I good") == ""

def test_single_word_prime():
    assert words_in_sentence("hi") == "hi"

def test_single_word_non_prime():
    assert words_in_sentence("test") == ""
