from solution import encode

def test_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_vowels_lowercase():
    assert encode('a') == 'C'
    assert encode('e') == 'G'
    assert encode('i') == 'K'
    assert encode('o') == 'Q'
    assert encode('u') == 'W'

def test_vowels_uppercase():
    assert encode('A') == 'c'
    assert encode('E') == 'g'
    assert encode('I') == 'k'
    assert encode('O') == 'q'
    assert encode('U') == 'w'

def test_consonants():
    assert encode('b') == 'B'
    assert encode('B') == 'b'
    assert encode('z') == 'Z'
    assert encode('Z') == 'z'

def test_empty():
    assert encode('') == ''
