from solution import encode

def test_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_empty():
    assert encode('') == ''

def test_all_vowels():
    assert encode('aeiouAEIOU') == 'CGKQWcgkqw'

def test_consonants():
    assert encode('bB') == 'Bb'
