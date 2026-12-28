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
    # "test" has length 4 (not prime)
    assert words_in_sentence("test") == ""

def test_single_word_length_one():
    # "a" has length 1 (treated as prime in the function's logic)
    assert words_in_sentence("a") == "a"

def test_various_word_lengths():
    # Lengths:
    # "I" -> 1 (prime in logic) -> kept
    # "am" -> 2 (prime) -> kept
    # "coding" -> 6 (not prime) -> dropped
    # "now" -> 3 (prime) -> kept
    sentence = "I am coding now"
    assert words_in_sentence(sentence) == "I am now"

def test_all_primes():
    # "to" (2), "be" (2), "or" (2), "not" (3)
    sentence = "to be or not"
    assert words_in_sentence(sentence) == "to be or not"

def test_all_non_primes():
    # "test" (4), "code" (4), "java" (4)
    sentence = "test code java"
    assert words_in_sentence(sentence) == ""

def test_large_prime_length():
    # "programming" has length 11 (prime)
    sentence = "programming is fun"
    # "is" -> 2 (prime), "fun" -> 3 (prime)
    assert words_in_sentence(sentence) == "programming is fun"
