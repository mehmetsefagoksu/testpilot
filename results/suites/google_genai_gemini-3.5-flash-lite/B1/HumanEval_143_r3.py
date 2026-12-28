from solution import words_in_sentence

def test_example_1():
    assert words_in_sentence("This is a test") == "is"

def test_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"

def test_single_word_prime_length():
    # length 2
    assert words_in_sentence("hi") == "hi"
    # length 3
    assert words_in_sentence("cat") == "cat"
    # length 5
    assert words_in_sentence("apple") == "apple"

def test_single_word_non_prime_length():
    # length 1 (1 is not considered prime by the implementation)
    assert words_in_sentence("a") == ""
    # length 4
    assert words_in_sentence("test") == ""
    # length 6
    assert words_in_sentence("banana") == ""

def test_multiple_words_mixed():
    # lengths:
    # "apple" -> 5 (prime)
    # "is" -> 2 (prime)
    # "good" -> 4 (not prime)
    # "for" -> 3 (prime)
    # "me" -> 2 (prime)
    assert words_in_sentence("apple is good for me") == "apple is for me"

def test_all_prime_lengths():
    assert words_in_sentence("py is fun") == "py is fun"

def test_all_non_prime_lengths():
    assert words_in_sentence("test book code") == ""

def test_edge_case_length_two_explicitly():
    # "not" has length 3 (prime)
    assert words_in_sentence("to be or not to be") == "to be or not to be"
