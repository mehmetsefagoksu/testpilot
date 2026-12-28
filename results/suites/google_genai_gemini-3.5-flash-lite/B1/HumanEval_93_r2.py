from solution import encode

def test_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_empty_string():
    assert encode('') == ''

def test_vowels_and_consonants():
    assert encode('aeiou') == 'CGKQW'
    assert encode('AEIOU') == 'cgkqw'

def test_mixed_case():
    assert encode('AbCdEf') == 'cBcDgF'

def test_only_consonants():
    assert encode('bcdfgh') == 'BCDFGH'
    assert encode('BCDFGH') == 'bcdfgh'
