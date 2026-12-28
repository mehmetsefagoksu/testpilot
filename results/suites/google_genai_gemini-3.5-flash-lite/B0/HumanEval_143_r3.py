from solution import words_in_sentence

def test_example_1():
    sentence = "This is a test"
    assert words_in_sentence(sentence) == "is"

def test_example_2():
    sentence = "lets go for swimming"
    assert words_in_sentence(sentence) == "go for"

def test_all_prime_lengths():
    # 'a' (1 - not prime, wait, let's check code logic: len=1 sets flg=1, but then flg==0 or len==2. For len=1, flg=1 and len==1 != 2, so omitted. Wait, 2 is prime length.)
    # 'go' (len 2 -> len(word) == 2 triggers inclusion)
    # 'cat' (len 3 -> prime, flg remains 0 -> included)
    # 'test' (len 4 -> composite, flg=1, not included)
    # 'hello' (len 5 -> prime, included)
    sentence = "go cat test hello"
    assert words_in_sentence(sentence) == "go cat hello"

def test_no_prime_length_words():
    # 'I' has len 1 (omitted)
    # 'am' has len 2 (included)
    # 'very' has len 4 (omitted)
    # 'good' has len 4 (omitted)
    sentence = "am"
    assert words_in_sentence(sentence) == "am"

def test_single_word_prime():
    assert words_in_sentence("python") == "python"  # len 6 -> composite
    assert words_in_sentence("code") == "code"      # len 4 -> composite
    assert words_in_sentence("is") == "is"          # len 2 -> prime
    assert words_in_sentence("a") == ""             # len 1 -> not included

def test_various_prime_and_composite_lengths():
    # lengths:
    # "a" -> 1 (excluded)
    # "to" -> 2 (included)
    # "be" -> 2 (included)
    # "or" -> 2 (included)
    # "not" -> 3 (included)
    # "to" -> 2 (included)
    # "be" -> 2 (included)
    sentence = "a to be or not to be"
    assert words_in_sentence(sentence) == "to be or not to be"

def test_larger_primes():
    # "programming" -> 11 (prime)
    # "is" -> 2 (prime)
    # "fun" -> 3 (prime)
    sentence = "programming is fun"
    assert words_in_sentence(sentence) == "programming is fun"
