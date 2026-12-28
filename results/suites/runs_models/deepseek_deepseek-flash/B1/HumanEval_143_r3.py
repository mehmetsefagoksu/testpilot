from solution import words_in_sentence


def test_example1():
    assert words_in_sentence("This is a test") == "is"


def test_example2():
    assert words_in_sentence("lets go for swimming") == "go for"


def test_all_single_letter_words():
    assert words_in_sentence("a b c") == ""


def test_two_letter_words():
    assert words_in_sentence("ab cd ef") == "ab cd ef"


def test_three_letter_words():
    assert words_in_sentence("abc def ghi") == "abc def ghi"


def test_four_letter_words():
    assert words_in_sentence("abcd efgh") == ""


def test_five_letter_words():
    assert words_in_sentence("abcde fghij") == "abcde fghij"


def test_six_letter_words():
    assert words_in_sentence("abcdef ghijkl") == ""


def test_mixed_lengths():
    assert words_in_sentence("a ab abc abcd abcde abcdef abcdefg") == "ab abc abcde abcdefg"


def test_single_word_prime():
    assert words_in_sentence("hello") == "hello"


def test_no_prime_words():
    assert words_in_sentence("a b c d") == ""


def test_seven_letter_word():
    assert words_in_sentence("abcdefg") == "abcdefg"


def test_eight_letter_word():
    assert words_in_sentence("abcdefgh") == ""


def test_nine_letter_word():
    assert words_in_sentence("abcdefghi") == ""


def test_eleven_letter_word():
    assert words_in_sentence("abcdefghijk") == "abcdefghijk"


def test_thirteen_letter_word():
    assert words_in_sentence("abcdefghijklm") == "abcdefghijklm"


def test_single_letter_alone():
    assert words_in_sentence("a") == ""


def test_two_letters_alone():
    assert words_in_sentence("ab") == "ab"


def test_order_preserved():
    assert words_in_sentence("abcdef abc ab abcd abcde") == "abc ab abcde"


def test_all_words_same_length():
    assert words_in_sentence("ab cd ef gh") == "ab cd ef gh"


def test_repeated_words():
    assert words_in_sentence("is is is") == "is is is"


def test_long_sentence():
    sentence = " ".join(["ab"] * 10)
    assert words_in_sentence(sentence) == " ".join(["ab"] * 10)


def test_prime_boundary_lengths():
    assert words_in_sentence("ab abc abcd abcde abcdef abcdefg") == "ab abc abcde abcdefg"
