from solution import words_in_sentence

def test_examples():
    assert words_in_sentence("This is a test") == "is"
    assert words_in_sentence("lets go for swimming") == "go for"

def test_word_lengths_various_primes():
    # Testing various word lengths from 1 to 11
    # Len 1: "I" (not prime) -> excluded
    # Len 2: "am" (prime) -> included
    # Len 3: "cat" (prime) -> included
    # Len 4: "dogs" (not prime) -> excluded
    # Len 5: "apple" (prime) -> included
    # Len 6: "orange" (not prime) -> excluded
    # Len 7: "banana" (6) wait, banana is 6. Let's use "chicken" (7) -> prime -> included
    sentence = "I am cat dogs apple orange chicken"
    assert words_in_sentence(sentence) == "am cat apple chicken"

def test_single_word_edge_cases():
    # Length 1 (non-prime)
    assert words_in_sentence("a") == ""
    # Length 2 (prime)
    assert words_in_sentence("to") == "to"
    # Length 3 (prime)
    assert words_in_sentence("cat") == "cat"
    # Length 4 (composite)
    assert words_in_sentence("four") == ""
    # Length 5 (prime)
    assert words_in_sentence("apple") == "apple"
    # Length 9 (composite, tested via range divisors)
    assert words_in_sentence("ninethhh") == "" # len 8? n-i-n-e-t-h-h-h is 8. Let's count "ninethh" (7)? n(1)i(2)n(3)e(4)t(5)h(6)h(7).
    assert words_in_sentence("abcefghi") == "" # length 8
    assert words_in_sentence("abcdefghi") == "" # length 9 (9%3 == 0)

def test_all_prime_and_non_prime():
    # Check length 2 explicitly (hits `len(word) == 2` branch or `flg == 0`)
    assert words_in_sentence("by") == "by"
    # Check length 1 explicitly
    assert words_in_sentence("I") == ""

def test_spacing_and_empty_split():
    assert words_in_sentence("   ") == ""
    assert words_in_sentence("is   go") == "is go"
