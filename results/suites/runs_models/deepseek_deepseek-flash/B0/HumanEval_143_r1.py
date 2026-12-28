import pytest
from solution import *


def test_example_1():
    assert words_in_sentence("This is a test") == "is"


def test_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"


def test_single_word_prime_length():
    assert words_in_sentence("abc") == "abc"


def test_single_word_length_two():
    assert words_in_sentence("ab") == "ab"


def test_single_word_length_one():
    assert words_in_sentence("a") == "a"


def test_single_word_compound_length():
    assert words_in_sentence("abcd") == ""


def test_all_words_length_one():
    assert words_in_sentence("a b c d") == "a b c d"


def test_all_words_length_two():
    assert words_in_sentence("ab cd ef") == "ab cd ef"


def test_all_words_non_prime():
    assert words_in_sentence("abcd abcde abcdef") == ""


def test_mixed_prime_and_non_prime_lengths():
    # lengths: 1(1), 2(2), 3(3), 4(4), 5(5), 6(6), 7(7)
    assert words_in_sentence("a ab abc abcd abcde abcdef abcdefg") == "a ab abc abcde abcdefg"


def test_order_preserved():
    assert words_in_sentence("xyz ab abcdefg a") == "xyz abcdefg a"


def test_empty_string():
    assert words_in_sentence("") == ""


def test_spaces_only():
    assert words_in_sentence("   ") == ""


def test_multiple_spaces_between_words():
    assert words_in_sentence("This   is   a   test") == "is"


def test_leading_and_trailing_spaces():
    assert words_in_sentence("  ab  abcde  ") == "ab abcde"


def test_prime_lengths_large():
    # 11 is prime, 12 is not, 13 is prime
    w11 = "a" * 11
    w12 = "b" * 12
    w13 = "c" * 13
    assert words_in_sentence(f"{w11} {w12} {w13}") == f"{w11} {w13}"


def test_non_prime_squares():
    # 4, 9, 16, 25 are composite
    words = ["a" * 4, "b" * 9, "c" * 16, "d" * 25]
    assert words_in_sentence(" ".join(words)) == ""


def test_primes_within_range():
    primes = [2, 3, 5, 7, 11, 13, 17, 19]
    words = ["x" * p for p in primes]
    assert words_in_sentence(" ".join(words)) == " ".join(words)


def test_composites_within_range():
    composites = [4, 6, 8, 9, 10, 12, 14, 15, 16]
    words = ["x" * c for c in composites]
    assert words_in_sentence(" ".join(words)) == ""
