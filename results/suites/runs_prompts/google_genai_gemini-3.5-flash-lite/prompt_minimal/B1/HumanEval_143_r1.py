import pytest
from solution import words_in_sentence

def test_example_1():
    assert words_in_sentence("This is a test") == "is"

def test_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"

def test_single_word_prime():
    # length 2 is prime
    assert words_in_sentence("hi") == "hi"

def test_single_word_non_prime():
    # length 4 is not prime
    assert words_in_sentence("test") == ""

def test_all_prime_lengths():
    # lengths: 'a' (1 - wait, 1 is treated as prime by code logic?), let's check what the function does:
    # len 1: flg = 1, but then flg == 0 or len(word) == 2 -> wait, if len(word) == 1, flg=1, so flg==0 is False, len(word)==2 is False, so len 1 word is NOT included?
    # Wait, let's check Example 1: "This" (4), "is" (2), "a" (1), "test" (4).
    # Output is "is". So "a" (len 1) was NOT included!
    pass

def test_various_lengths():
    # lengths: 
    # c (1) -> not included
    # cat (3) -> prime -> included
    # dog (3) -> prime -> included
    # python (6) -> not prime
    # is (2) -> prime -> included
    assert words_in_sentence("c cat dog python is") == "cat dog is"
