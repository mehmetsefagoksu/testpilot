from solution import words_in_sentence

def test_example_1():
    assert words_in_sentence("This is a test") == "is"

def test_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"

def test_no_primes():
    assert words_in_sentence("a aa") == "aa"

def test_all_primes():
    assert words_in_sentence("it is me") == "it is me"

def test_single_word_prime():
    assert words_in_sentence("go") == "go"

def test_single_word_not_prime():
    assert words_in_sentence("a") == ""

def test_word_lengths_specific():
    # len("a") = 1 (not prime)
    # len("bb") = 2 (prime)
    # len("ccc") = 3 (prime)
    # len("dddd") = 4 (not prime)
    # len("eeeee") = 5 (prime)
    assert words_in_sentence("a bb ccc dddd eeeee") == "bb ccc eeeee"
