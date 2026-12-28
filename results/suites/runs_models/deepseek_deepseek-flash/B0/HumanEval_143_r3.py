from solution import *


def test_example_1():
    assert words_in_sentence("This is a test") == "is"


def test_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"


def test_empty_string():
    assert words_in_sentence("") == ""


def test_single_word_of_length_one():
    assert words_in_sentence("a") == ""


def test_single_word_of_length_two():
    assert words_in_sentence("ab") == "ab"


def test_single_word_of_length_three():
    assert words_in_sentence("abc") == "abc"


def test_single_word_of_length_four():
    assert words_in_sentence("abcd") == ""


def test_single_word_of_length_five():
    assert words_in_sentence("abcde") == "abcde"


def test_single_word_of_length_six():
    assert words_in_sentence("abcdef") == ""


def test_single_word_of_length_seven():
    assert words_in_sentence("abcdefg") == "abcdefg"


def test_single_word_of_length_nine():
    assert words_in_sentence("abcdefghi") == ""


def test_single_word_of_length_eleven():
    # 11 is prime, though the implementation has a quirk: range(2, 11) never
    # divides 11, so it is correctly kept
    assert words_in_sentence("abcdefghijk") == "abcdefghijk"


def test_all_prime_lengths_preserved_in_order():
    assert words_in_sentence("go is for abcde ab") == "go is for abcde ab"


def test_all_non_prime_lengths_removed():
    assert words_in_sentence("a abcd abcdef abcd") == ""


def test_mixed_words_order_preserved():
    assert words_in_sentence("abcd hi abcdef world abcde a") == "hi world abcde"
