from solution import words_in_sentence


def test_example1():
    assert words_in_sentence("This is a test") == "is"


def test_example2():
    assert words_in_sentence("lets go for swimming") == "go for"


def test_single_word_prime():
    assert words_in_sentence("abc") == "abc"


def test_single_word_not_prime():
    assert words_in_sentence("abcd") == ""


def test_single_word_length_two():
    assert words_in_sentence("ab") == "ab"


def test_single_char_word_excluded():
    # a single letter word is not considered a prime-length word by the implementation
    assert words_in_sentence("a") == ""


def test_single_char_words_in_sentence():
    assert words_in_sentence("a b c d") == ""


def test_all_non_prime():
    assert words_in_sentence("test word here") == ""


def test_all_primes():
    assert words_in_sentence("ab abc abcde abcdefg") == "ab abc abcde abcdefg"


def test_length_four_non_prime():
    assert words_in_sentence("ab abcd") == "ab"


def test_length_six_non_prime():
    assert words_in_sentence("abcdef") == ""


def test_length_nine_non_prime():
    assert words_in_sentence("abcdefghi") == ""


def test_mixed_lengths_exact():
    # "am"(2) prime, "not"(3) prime, "ready"(5) prime, "when"(4) not prime, "i"(1) excluded
    assert words_in_sentence("i am not ready when") == "am not ready"


def test_long_sentence_ordering():
    sentence = "aa bbb cccc ddddd eeeeee fffffff"
    # lengths 2,3,4,5,6,7
    assert words_in_sentence(sentence) == "aa bbb ddddd fffffff"


def test_multiple_spaces():
    assert words_in_sentence("ab   abc") == "ab abc"


def test_leading_trailing_spaces():
    assert words_in_sentence("  ab abc  ") == "ab abc"


def test_length_eleven_prime():
    assert words_in_sentence("abcdefghijk") == "abcdefghijk"


def test_length_twelve_non_prime():
    assert words_in_sentence("abcdefghijkl") == ""


def test_length_thirteen_prime():
    assert words_in_sentence("abcdefghijklm") == "abcdefghijklm"


def test_length_seventeen_prime():
    word = "a" * 17
    assert words_in_sentence(word) == word


def test_length_fourteen_non_prime():
    assert words_in_sentence("a" * 14) == ""


def test_length_fifteen_non_prime():
    assert words_in_sentence("a" * 15) == ""


def test_length_sixteen_non_prime():
    assert words_in_sentence("a" * 16) == ""


def test_length_nineteen_prime():
    word = "a" * 19
    assert words_in_sentence(word) == word


def test_length_twenty_non_prime():
    assert words_in_sentence("a" * 20) == ""


def test_uppercase_words():
    assert words_in_sentence("Ab ABC ABCD") == "Ab ABC"


def test_all_length_two_words():
    assert words_in_sentence("aa bb cc") == "aa bb cc"


def test_order_preserved():
    sentence = "xyz abcd xy abcdw"
    # lengths 3,4,2,5
    assert words_in_sentence(sentence) == "xyz xy abcdw"
