import pytest
from solution import encode

def test_encode_basic_test():
    assert encode('test') == 'TGST'

def test_encode_phrase_example():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_encode_all_vowels_lowercase():
    # 'a' -> 'c', 'e' -> 'g', 'i' -> 'k', 'o' -> 'q', 'u' -> 'w'
    # Swapped case makes them uppercase first, then replaced. Wait, let's trace:
    # 'aeiou'.swapcase() -> 'AEIOU'
    # 'AEIOU' in vowels_replace -> replaces with 'CGKQW' (wait, ord('A') + 2 is 'C', etc.)
    # Let's verify: vowels = "aeiouAEIOU"
    # vowels_replace maps 'a'->'c', ..., 'A'->'C', etc.
    # If input is 'aeiou', swapcase() turns it to 'AEIOU'.
    # 'AEIOU' matches the uppercase keys in vowels_replace.
    # ord('A') + 2 = ord('C'), ord('E') + 2 = ord('G'), etc.
    # So 'aeiou' -> 'CGKQW'.
    assert encode('aeiou') == 'CGKQW'

def test_encode_all_vowels_uppercase():
    # 'AEIOU'.swapcase() -> 'aeiou'
    # 'aeiou' matches lowercase keys in vowels_replace.
    # ord('a') + 2 = ord('c'), etc.
    assert encode('AEIOU') == 'cgkqw'

def test_encode_consonants_only():
    # 'bcdfghjklmnpqrstvwxyz'.swapcase() -> 'BCDFGHJKLMNPQRSTVWXYZ'
    # No vowels, so only case is swapped.
    assert encode('bcd') == 'BCD'
    assert encode('BCD') == 'bcd'

def test_encode_empty_string():
    assert encode('') == ''
