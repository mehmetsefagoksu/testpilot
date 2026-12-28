from solution import encode

def test_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_empty_string():
    assert encode('') == ''

def test_vowels():
    assert encode('aeiou') == 'CGKQW'
    assert encode('AEIOU') == 'cgkqw'

def test_consonants():
    assert encode('bcdfghjklmnpqrstvwxyz') == 'BCDFGHJKLMNPQRSTVWXYZ'
    assert encode('BCDFGHJKLMNPQRSTVWXYZ') == 'bcdfghjklmnpqrstvwxyz'
