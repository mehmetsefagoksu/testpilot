from solution import words_in_sentence


def test_docstring_example_1():
    assert words_in_sentence("This is a test") == "is"


def test_docstring_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"


def test_empty_sentence():
    assert words_in_sentence("") == ""


def test_single_letter_word():
    # length 1 is not considered prime by the implementation
    assert words_in_sentence("a") == ""


def test_two_letter_word():
    assert words_in_sentence("ab") == "ab"


def test_three_letter_word_is_prime():
    assert words_in_sentence("abc") == "abc"


def test_four_letter_word_not_prime():
    assert words_in_sentence("abcd") == ""


def test_five_letter_word_is_prime():
    assert words_in_sentence("abcde") == "abcde"


def test_six_letter_word_not_prime():
    assert words_in_sentence("abcdef") == ""


def test_seven_letter_word_is_prime():
    assert words_in_sentence("abcdefg") == "abcdefg"


def test_eight_and_nine_letter_words_not_prime():
    assert words_in_sentence("abcdefgh abcdefghi") == ""


def test_multiple_words_preserve_order():
    assert words_in_sentence("hello world ab cd efg") == "hello world ab cd efg"


def test_all_single_letter_words():
    assert words_in_sentence("i a b c") == ""


def test_ninety_seven_letter_prime_word():
    word = "abcdefghij" * 9 + "abcdefg"
    assert len(word) == 97
    assert words_in_sentence(word) == word


def test_ninety_eight_letter_word_not_prime():
    assert words_in_sentence("a" * 98) == ""


def test_hundred_letter_word_not_prime():
    assert words_in_sentence("a" * 100) == ""


def test_mixed_lengths():
    sentence = "i am a man of few words but this is fine"
    assert words_in_sentence(sentence) == "am man of few words but is"


def test_multiple_spaces_between_words():
    assert words_in_sentence("hello   world   ab") == "hello world ab"


def test_only_non_prime_words():
    assert words_in_sentence("four six eight nine") == "six eight"


def test_primes_up_to_ten():
    expected = "ab abc abcde abcdefg"
    sentence = "ab abc abcd abcde abcdef abcdefg abcdefgh abcdefghi"
    assert words_in_sentence(sentence) == expected


def test_prime_eleven():
    assert words_in_sentence("abcdefghijk") == "abcdefghijk"


def test_non_prime_twelve_thirteen():
    assert words_in_sentence("a" * 12) == ""
    assert words_in_sentence("a" * 13) == "a" * 13
