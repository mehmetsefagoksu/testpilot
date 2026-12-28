import pytest
from solution import encode

def test_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_vowels_swap_and_replace():
    # 'a' -> swapped case -> 'A' -> +2 in ascii -> 'C'
    assert encode('a') == 'C'
    # 'E' -> swapped case -> 'e' -> +2 in ascii -> 'g'
    assert encode('E') == 'g'

def test_consonants_swap_case():
    assert encode('b') == 'B'
    assert encode('Z') == 'z'
