from solution import words_in_sentence

def test_example_1():
    assert words_in_sentence("This is a test") == "is"

def test_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"

def test_prime_lengths_and_composites():
    # word length 1: len(word) == 1 -> flg = 1 (not prime) -> excluded
    # word length 2: len(word) == 2 -> len(word) == 2 condition -> included
    # word length 3: prime -> included ("cat" -> 3)
    # word length 4: composite -> excluded ("test" -> 4)
    # word length 5: prime -> included ("apple" -> 5)
    # word length 6: composite -> excluded ("banana" -> 6)
    # word length 7: prime -> included ("science" -> 7)
    assert words_in_sentence("a to be cat test apple banana science") == "to be cat apple science"
