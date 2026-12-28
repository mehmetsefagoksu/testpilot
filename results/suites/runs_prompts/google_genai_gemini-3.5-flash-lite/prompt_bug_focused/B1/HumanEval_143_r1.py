from solution import words_in_sentence

def test_example_1():
    assert words_in_sentence("This is a test") == "is"

def test_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"

def test_length_one_word():
    # Length 1 is not prime, should be excluded
    assert words_in_sentence("a") == ""
    assert words_in_sentence("I do it") == "do it"

def test_length_two_word():
    # Length 2 is prime
    assert words_in_sentence("it is an ox") == "it is an ox"

def test_various_prime_and_composite_lengths():
    # r-a-b-b-i-t is length 6? r(1)a(2)b(3)b(4)i(5)t(6).
    # Let's check why "rabbit" was filtered out:
    # len("rabbit") = 6. i goes from 2 to 5. 6 % 2 == 0 -> flg = 1. So length 6 is composite.
    assert words_in_sentence("cat dogs tiger rabbit gorilla") == "cat tiger gorilla"

def test_multiple_spaces_and_casing():
    # Sentence with words of different lengths
    assert words_in_sentence("be be be be be") == "be be be be be"
    assert words_in_sentence("a bb ccc dddd eeeee ffffff ggggggg") == "bb ccc eeeee ggggggg"
