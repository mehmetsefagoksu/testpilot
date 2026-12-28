from solution import words_in_sentence

def test_example_1():
    sentence = "This is a test"
    assert words_in_sentence(sentence) == "is"

def test_example_2():
    sentence = "lets go for swimming"
    assert words_in_sentence(sentence) == "go for"

def test_word_length_one():
    # Length 1 is not prime according to standard math, but the code explicitly sets flg = 1 for len 1,
    # and then checks `if flg == 0 or len(word) == 2:` -> since len(word) is 1, flg is 1 and len(word) == 2 is False,
    # so length 1 should be excluded.
    assert words_in_sentence("a") == ""
    assert words_in_sentence("I am a boy") == "am"

def test_word_length_two():
    # Length 2 is prime, and explicitly handled by `len(word) == 2` in the solution.
    assert words_in_sentence("to") == "to"
    assert words_in_sentence("hi go do") == "hi go do"

def test_word_length_three():
    # Length 3 is prime. range(2, 3) is just [2], length 3 % 2 != 0, flg remains 0.
    assert words_in_sentence("cat") == "cat"

def test_word_length_four():
    # Length 4 is composite. 4 % 2 == 0, flg becomes 1.
    assert words_in_sentence("test") == ""
    assert words_in_sentence("book") == ""

def test_word_length_five():
    # Length 5 is prime. range(2, 5) -> 2, 3, 4. None divide 5. flg remains 0.
    assert words_in_sentence("apple") == "apple"

def test_composite_lengths():
    # Length 6: 6 % 2 == 0, flg = 1.
    assert words_in_sentence("banana") == ""

def test_mixed_sentence():
    # "it" (2 - prime), "is" (2 - prime), "sunny" (5 - prime), "today" (5 - prime)
    sentence = "it is sunny today"
    assert words_in_sentence(sentence) == "it is sunny today"

def test_all_filtered_out():
    # "a" (1 - not prime), "bbbb" (4 - composite)
    assert words_in_sentence("a bbbb") == ""

def test_single_letter_boundary():
    # Constraint: 1 <= len(sentence) <= 100, sentence contains only letters.
    # Single character word 'z' -> len 1 -> excluded.
    assert words_in_sentence("z") == ""
