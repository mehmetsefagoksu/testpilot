from solution import *

def test_example_1():
    assert words_in_sentence("This is a test") == "is"

def test_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"

def test_prime_lengths_and_composites():
    # length 2 is prime (explicitly handled in `if flg == 0 or len(word) == 2`)
    # length 3 is prime
    # length 4 is composite
    # length 5 is prime
    # length 1 is length 1 (flg = 1)
    assert words_in_sentence("a ab abc abcd abcde") == "ab abc abcde"
