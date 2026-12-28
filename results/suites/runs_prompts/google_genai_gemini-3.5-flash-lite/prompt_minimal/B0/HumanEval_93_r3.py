import pytest
from solution import encode

def test_encode_basic_test():
    assert encode('test') == 'TGST'

def test_encode_complex_example():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_encode_only_vowels():
    # 'a' -> swapped case 'A' -> replace with 'C'
    # 'e' -> swapped case 'E' -> replace with 'G'
    # 'i' -> swapped case 'I' -> replace with 'K'
    # 'o' -> swapped case 'O' -> replace with 'Q'
    # 'u' -> swapped case 'U' -> replace with 'W'
    assert encode('aeiou') == 'CGKQW'
    assert encode('AEIOU') == 'cgkqw'

def test_encode_only_consonants():
    assert encode('bcdfg') == 'BCDFG'
    assert encode('BCDFG') == 'bcdfg'

def test_encode_mixed_case_and_spaces():
    # 'a' (swapped to A -> C), ' ' (space remains space)
    assert encode('a b c') == 'C B C'
