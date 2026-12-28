from solution import *

def test_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_empty_string():
    assert encode('') == ''

def test_vowels_lowercase_and_uppercase():
    assert encode('aeiou') == 'CGKQW'
    assert encode('AEIOU') == 'cgkqw'

def test_consonants_case_swap():
    assert encode('b') == 'B'
    assert encode('B') == 'b'
    assert encode('bcd') == 'BCD'
    assert encode('XYZ') == 'xyz'

def test_mixed_string():
    assert encode('Hello World') == 'hGLLQ wQRLD'
