from solution import words_in_sentence

def test_example_1():
    sentence = "This is a test"
    # Word lengths: This (4 - composite), is (2 - prime), a (1 - not prime), test (4 - composite)
    # Wait, let's trace the function's prime logic for length 2:
    # len(word) == 2 -> range(2, 2) is empty, flg remains 0. Then `len(word) == 2` triggers `new_lst.append(word)`.
    # Length 1: len(word) == 1 sets flg = 1. `len(word) == 2` is False. So "a" (len 1) is excluded.
    # Length 4: len(word) == 4, range(2, 4) checks i=2, 4%2==0 -> flg=1. Excluded.
    # So "is" (len 2) should be included.
    assert words_in_sentence("This is a test") == "is"

def test_example_2():
    sentence = "lets go for swimming"
    # lets: len 4 -> composite
    # go: len 2 -> prime
    # for: len 3 -> prime (range(2,3) -> i=2, 3%2 != 0 -> flg=0)
    # swimming: len 8 -> composite
    assert words_in_sentence("lets go for swimming") == "go for"

def test_length_one_word():
    # Length 1 words have flg = 1 and len(word) == 2 is False -> ignored
    assert words_in_sentence("a") == ""
    assert words_in_sentence("I am a boy") == "am" # "I" (1), "am" (2), "a" (1), "boy" (3) -> "am boy"

def test_length_two_word():
    # Length 2 words are explicitly caught by `len(word) == 2`
    assert words_in_sentence("to be or not to be") == "to be to be"

def test_length_three_word():
    # Length 3: range(2, 3) checks i=2. If not divisible, flg=0.
    assert words_in_sentence("cat dog run") == "cat dog run"

def test_composite_lengths():
    # Length 4, 6, 8, etc.
    assert words_in_sentence("test four code") == ""

def test_prime_and_composite_mixed():
    # 2 (prime), 3 (prime), 4 (comp), 5 (prime), 6 (comp), 7 (prime)
    # Let's construct words of lengths 2, 3, 4, 5, 6, 7
    # len 2: "hi"
    # len 3: "cat"
    # len 4: "four"
    # len 5: "apple"
    # len 6: "banana"
    # len 7: "gorilla"
    sentence = "hi cat four apple banana gorilla"
    # Expected lengths to be kept: 2, 3, 5, 7 -> "hi cat apple gorilla"
    assert words_in_sentence(sentence) == "hi cat apple gorilla"

def test_single_letter_boundary():
    # Constraint says 1 <= len(sentence) <= 100
    assert words_in_sentence("z") == ""

def test_max_length_prime_word():
    # A word of length 7 (prime)
    assert words_in_sentence("abcdefg") == "abcdefg"
