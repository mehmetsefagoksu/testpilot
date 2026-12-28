from solution import words_in_sentence

def test_example_1():
    sentence = "This is a test"
    # Word lengths: This(4 - not prime), is(2 - prime), a(1 - not prime), test(4 - not prime)
    assert words_in_sentence(sentence) == "is"

def test_example_2():
    sentence = "lets go for swimming"
    # Word lengths: lets(4), go(2), for(3), swimming(8)
    # Prime lengths: go (2), for (3)
    assert words_in_sentence(sentence) == "go for"

def test_single_letter_words():
    # Length 1 is not prime, should be filtered out
    assert words_in_sentence("a i u") == ""

def test_length_two_prime():
    # Length 2 is prime (specifically handled in implementation)
    assert words_in_sentence("to do be") == "to do be"

def test_length_three_prime():
    # Length 3 is prime
    assert words_in_sentence("cat dog bat") == "cat dog bat"

def test_various_prime_and_composite_lengths():
    # Lengths: 
    # a (1 - no)
    # an (2 - yes)
    # cat (3 - yes)
    # test (4 - no)
    # apple (5 - yes)
    # banana (6 - no)
    # seventh (7 - yes)
    # ordinary (8 - no)
    sentence = "a an cat test apple banana seventh ordinary"
    assert words_in_sentence(sentence) == "an cat apple seventh"

def test_all_prime_lengths():
    # lengths: 2, 3, 5, 7
    sentence = "it cat apple seventh"
    assert words_in_sentence(sentence) == "it cat apple seventh"

def test_all_composite_lengths():
    # lengths: 4, 6, 8, 9
    sentence = "test banana swimming swimming" # 8 is swimming
    # Let's use words of length 4, 6, 9
    # test (4), banana (6), beautiful (9)
    sentence = "test banana beautiful"
    assert words_in_sentence(sentence) == ""

def test_boundary_length_100():
    # Test maximum constraint length 100
    # 97 is a prime number
    word_97 = "a" * 97
    assert words_in_sentence(word_97) == word_97

    # 100 is a composite number
    word_100 = "a" * 100
    assert words_in_sentence(word_100) == ""
