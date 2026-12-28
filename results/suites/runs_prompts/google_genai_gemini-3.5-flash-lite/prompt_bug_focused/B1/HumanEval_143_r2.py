from solution import words_in_sentence

def test_example_1():
    assert words_in_sentence("This is a test") == "is"

def test_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"

def test_prime_length_words():
    # Lengths:
    # "a" -> 1 (not prime)
    # "at" -> 2 (prime)
    # "cat" -> 3 (prime)
    # "cats" -> 4 (not prime)
    # "apple" -> 5 (prime)
    # "banana" -> 6 (not prime)
    assert words_in_sentence("a at cat cats apple banana") == "at cat apple"

def test_all_lengths_small():
    # len 1: "a"
    # len 2: "be"
    # len 3: "cat"
    # len 4: "door" (composite)
    assert words_in_sentence("a be cat door") == "be cat"

def test_prime_and_composite_lengths():
    # "hi" (2), "dog" (3), "tiger" (5), "elephant" (8), "panther" (7)
    assert words_in_sentence("hi dog tiger elephant panther") == "hi dog tiger panther"

def test_single_word_sentences():
    assert words_in_sentence("a") == ""
    assert words_in_sentence("to") == "to"
    assert words_in_sentence("cat") == "cat"
    assert words_in_sentence("doggy") == "doggy"
    assert words_in_sentence("four") == ""

def test_multiple_spaces():
    assert words_in_sentence("  go   to  ") == "go to"
