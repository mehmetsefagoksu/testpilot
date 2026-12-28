import pytest

from solution import *


def test_words_in_sentence_example_1():
    assert words_in_sentence("This is a test") == "is"


def test_words_in_sentence_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"


def test_words_in_sentence_single_letter_words():
    assert words_in_sentence("a b c") == "a b c"


def test_words_in_sentence_two_letter_words():
    assert words_in_sentence("is it to") == "is it to"


def test_words_in_sentence_mixed_lengths():
    assert words_in_sentence("a ab abc abcd abcde") == "a ab abc abcde"


def test_words_in_sentence_empty_string():
    assert words_in_sentence("") == ""


def test_words_in_sentence_all_words_non_prime():
    assert words_in_sentence("four six eight") == ""


def test_words_in_sentence_preserves_order():
    assert words_in_sentence("two go here prime") == "two go prime"


def test_words_in_sentence_single_word():
    assert words_in_sentence("hello") == "hello"


def test_words_in_sentence_longer_words():
    assert words_in_sentence("eleven thirteen seventeen") == "eleven thirteen seventeen"


def test_words_in_sentence_boundary_prime_lengths():
    # lengths 2, 3, 5, 7, 11, 13, 17, 19 are prime
    sentence = (
        "ab cde abcde abcdefg "
        "abcdefghijk abcdefghijklm "
        "abcdefghijklmnopq abcdefghijklmnopqrs"
    )
    assert words_in_sentence(sentence) == (
        "ab cde abcde abcdefg "
        "abcdefghijk abcdefghijklm "
        "abcdefghijklmnopq abcdefghijklmnopqrs"
    )


def test_words_in_sentence_multiple_spaces():
    assert words_in_sentence("is    a   test") == "is"
