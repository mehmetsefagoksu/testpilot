from solution import *


def test_example1():
    assert words_in_sentence("This is a test") == "is"


def test_example2():
    assert words_in_sentence("lets go for swimming") == "go for"


def test_single_letter_words():
    assert words_in_sentence("a b c") == ""


def test_two_letter_word():
    assert words_in_sentence("go ab") == "go ab"


def test_prime_lengths():
    assert words_in_sentence("ab abc abcd abcde abcdef abcdefg") == "ab abc abcde abcdefg"


def test_no_prime_lengths():
    assert words_in_sentence("abcd abcdef") == ""


def test_empty_sentence():
    assert words_in_sentence(" ") == ""


def test_single_ten_letter_word():
    assert words_in_sentence("abcdefghij") == ""


def test_mixed_primes_and_non_primes():
    assert words_in_sentence("a ab abc abcd abcde abcdef abcdefg abcdefgh abcdefghi abcdefghij") == "ab abc abcde abcdefg"


def test_two_letter_words_multiple():
    assert words_in_sentence("is it me") == "is it me"


def test_single_word_prime_length_three():
    assert words_in_sentence("cat") == "cat"


def test_single_word_length_one():
    assert words_in_sentence("x") == ""
