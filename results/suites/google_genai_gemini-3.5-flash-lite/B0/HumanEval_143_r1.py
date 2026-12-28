from solution import words_in_sentence

def test_example_1():
    sentence = "This is a test"
    assert words_in_sentence(sentence) == "is"

def test_example_2():
    sentence = "lets go for swimming"
    assert words_in_sentence(sentence) == "go for"

def test_single_word_prime_length():
    # "go" has length 2 (prime)
    assert words_in_sentence("go") == "go"

def test_single_word_non_prime_length():
    # "cat" has length 3 (prime), wait, "cats" has length 4 (not prime)
    assert words_in_sentence("cats") == ""

def test_all_prime_lengths():
    # "i" (1 -> not prime in standard math, but check implementation logic: len==1 sets flg=1, but wait!
    # Let's trace len == 1:
    # "i" -> len=1 -> flg=1. range(2, 1) is empty. 
    # then `if flg == 0 or len(word) == 2:` -> flg is 1 and len is 1, so it is NOT appended.
    # What about len = 2? len(word) == 2 triggers `len(word) == 2` which appends it.
    # What about len = 3? "cat" -> len=3 -> flg=0, range(2, 3) checks i=2, 3%2 != 0, flg stays 0. Appended!
    # What about len = 5? "apple" -> len=5 -> flg=0, range(2, 5) checks 2, 3, 4. None divide 5. Appended!
    # Let's verify word lengths:
    # len 2: "to" (prime)
    # len 3: "cat" (prime)
    # len 5: "apple" (prime)
    assert words_in_sentence("to cat apple") == "to cat apple"

def test_composite_lengths():
    # len 4: "test"
    # len 6: "python"
    assert words_in_sentence("test python") == ""

def test_mixed_lengths():
    # "a" -> len 1 (not prime, flg=1, len!=2 -> skipped)
    # "am" -> len 2 (prime -> included)
    # "bat" -> len 3 (prime -> included)
    # "bats" -> len 4 (composite -> skipped)
    # "apple" -> len 5 (prime -> included)
    assert words_in_sentence("a am bat bats apple") == "am bat apple"

def test_sentence_with_length_two_word():
    assert words_in_sentence("it is ok") == "it is ok"
