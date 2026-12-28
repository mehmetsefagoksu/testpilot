from solution import *

def test_encode_basic():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_encode_empty_string():
    assert encode('') == ''

def test_encode_case_swapping_and_vowels():
    # 'a' -> swapped to 'A' (wait, let's trace:
    # 1. message = message.swapcase() -> 'a' becomes 'A'
    # 2. 'A' is in vowels ('aeiouAEIOU')
    # 3. vowels_replace maps 'A' to chr(ord('A') + 2) = 'C'
    assert encode('a') == 'C'
    assert encode('A') == 'c'

def test_encode_all_lowercase_vowels():
    # 'a' -> 'A' -> 'C'
    # 'e' -> 'E' -> 'G'
    # 'i' -> 'I' -> 'K'
    # 'o' -> 'O' -> 'Q'
    # 'u' -> 'U' -> 'W'
    assert encode('aeiou') == 'CGKQW'

def test_encode_all_uppercase_vowels():
    # 'A' -> 'a' -> 'c'
    # 'E' -> 'e' -> 'g'
    # 'I' -> 'i' -> 'k'
    # 'O' -> 'o' -> 'q'
    # 'U' -> 'u' -> 'w'
    assert encode('AEIOU') == 'cgkqw'

def test_encode_consonants():
    # 'b' -> 'B' (not a vowel, stays 'B')
    # 'B' -> 'b' (not a vowel, stays 'b')
    assert encode('bB') == 'Bb'

def test_encode_mixed_alphabet():
    # 'z' -> 'Z' (not a vowel)
    # 'Z' -> 'z' (not a vowel)
    assert encode('zZ') == 'Zz'
