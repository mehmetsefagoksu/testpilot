from solution import *


def test_example1():
    assert words_in_sentence("This is a test") == "is"


def test_example2():
    assert words_in_sentence("lets go for swimming") == "go for"


def test_single_word_prime_length():
    assert words_in_sentence("abc") == "abc"


def test_single_word_length_one():
    assert words_in_sentence("a") == ""


def test_single_word_length_two():
    assert words_in_sentence("ab") == "ab"


def test_multiple_selected():
    assert words_in_sentence("a bb ccc dddd") == "bb ccc"


def test_multi_char_prime():
    assert words_in_sentence("hello world") == "hello world"


def test_word_length_eleven():
    # 11 is prime
    assert words_in_sentence("abcdefghijk") == "abcdefghijk"


def test_non_prime_composites():
    # lengths 4, 6, 8, 9, 10 are non-prime (and > 2)
    assert words_in_sentence("aaaa bbbbbb cccccccc ddddddddd eeeeeeeeee") == ""


def test_prime_lengths_all():
    # 2,3,5,7 are prime; 4,6 are not
    s = "ab cde efgh ijklm nopqrs tuvwxyz"
    assert words_in_sentence(s) == "ab cde ijklm tuvwxyz"


def test_all_words_selected():
    assert words_in_sentence("is go abcde") == "is go abcde"


def test_only_two_letter_word():
    assert words_in_sentence("a bb") == "bb"


def test_length_one_words_excluded():
    assert words_in_sentence("I a an") == "an"


def test_empty_string():
    assert words_in_sentence("") == ""


def test_order_preserved():
    assert words_in_sentence("zzz aaa bb cccc ddddd") == "zzz aaa bb ddddd"
