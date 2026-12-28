import pytest
from solution import encode

def test_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_vowels_replacement():
    # 'a' -> swapcase -> 'A' -> replace -> 'C'
    # 'e' -> swapcase -> 'E' -> replace -> 'G'
    # 'i' -> swapcase -> 'I' -> replace -> 'K'
    # 'o' -> swapcase -> 'O' -> replace -> 'Q'
    # 'u' -> swapcase -> 'U' -> replace -> 'W'
    assert encode('aeiou') == 'CGKQW'
    assert encode('AEIOU') == 'cgkqw'

def test_consonants_case_swap():
    assert encode('abcde') == 'CBCDG'
    assert encode('XYZ') == 'xyz'
