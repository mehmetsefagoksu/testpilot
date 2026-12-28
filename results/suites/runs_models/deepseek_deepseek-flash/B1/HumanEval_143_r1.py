import pytest
from solution import *


def test_example1():
    assert words_in_sentence("This is a test") == "is"


def test_example2():
    assert words_in_sentence("lets go for swimming") == "go for"


def test_single_two_letter_word():
    assert words_in_sentence("ab") == "ab"


def test_single_one_letter_word():
    assert words_in_sentence("a") == ""


def test_two_letter_word_kept():
    assert words_in_sentence("to be or not to be") == "to be or not to be"


def test_three_letter_words():
    assert words_in_sentence("cat dog") == "cat dog"


def test_prime_lengths_2_3_5_7_11():
    assert words_in_sentence("ab abc abcde abcdefg abcdefghijk") == (
        "ab abc abcde abcdefg abcdefghijk"
    )


def test_four_and_six_dropped():
    # "tests" has length 5 (prime) so it is kept; "test" has length 4
    assert words_in_sentence("test tests") == "tests"


def test_all_composite_lengths():
    assert words_in_sentence("aabbccdddd eeeeefffffggggg") == ""


def test_mixed_lengths():
    # 5, 2, 5 -> all prime
    assert words_in_sentence("hello hi there") == "hello hi there"


def test_prime_lengths_multiple():
    # lengths: 5, 2, 3, 7
    assert words_in_sentence("hello ab abc abcdefg") == "hello ab abc abcdefg"


def test_length_six_and_eight_removed():
    assert words_in_sentence("abcdef abcdefgh") == ""


def test_many_words_order_preserved():
    # "i"(1) dropped, "am"(2) kept, "a"(1) dropped, "good"(4) dropped,
    # "boy"(3) kept, "and"(3) kept, "girl"(4) dropped
    assert words_in_sentence("i am a good boy and girl") == "am boy and"


def test_length_nine_dropped():
    assert words_in_sentence("aaaaaaaaa bb") == "bb"


def test_length_ten_dropped():
    assert words_in_sentence("aaaaaaaaaa abc") == "abc"


def test_no_words_match_returns_empty_string():
    assert words_in_sentence("aaaa bbbbbb") == ""


def test_single_composite_word():
    assert words_in_sentence("four") == ""


def test_result_is_string():
    assert isinstance(words_in_sentence("This is a test"), str)


def test_result_is_string_when_empty():
    assert isinstance(words_in_sentence("aaaa"), str)


def test_all_words_kept_order():
    assert words_in_sentence("go hi cat") == "go hi cat"


def test_seven_length_word_kept():
    assert words_in_sentence("abcdefg hi") == "abcdefg hi"


def test_eleven_length_word_kept():
    assert words_in_sentence("abcdefghijk zz") == "abcdefghijk zz"


def test_long_sentence_mixed():
    # The(3)p quick(5)p brown(5)p fox(3)p jumps(5)p over(4)x the(3)p
    # lazy(4)x dog(3)p while(5)p a(1)x cat(3)p sits(4)x and(3)p
    # eleven(6)x chickens(8)x run(3)p
    sentence = (
        "The quick brown fox jumps over the lazy dog while a cat sits "
        "and eleven chickens run"
    )
    assert words_in_sentence(sentence) == "The quick brown fox jumps the dog while cat and run"
