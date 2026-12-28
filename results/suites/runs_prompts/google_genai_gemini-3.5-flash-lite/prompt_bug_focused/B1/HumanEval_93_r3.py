from solution import encode

def test_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_vowels_lowercase():
    assert encode('aeiou') == 'CGKQW'

def test_vowels_uppercase():
    assert encode('AEIOU') == 'cgkqw'

def test_consonants():
    assert encode('bcdfghjklmnpqrstvwxyz') == 'BCDFGHJKLMNPQRSTVWXYZ'
