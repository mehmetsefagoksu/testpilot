from solution import encode

def test_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_lowercase_vowels():
    # After swapcase, lowercase vowels become uppercase, then replaced by vowels_replace:
    # 'a' -> 'A' -> 'C'
    # 'e' -> 'E' -> 'G'
    # 'i' -> 'I' -> 'K'
    # 'o' -> 'O' -> 'Q'
    # 'u' -> 'U' -> 'W'
    assert encode('a') == 'C'
    assert encode('e') == 'G'
    assert encode('i') == 'K'
    assert encode('o') == 'Q'
    assert encode('u') == 'W'

def test_uppercase_vowels():
    # After swapcase, uppercase vowels become lowercase, then replaced by vowels_replace:
    # 'A' -> 'a' -> 'c'
    # 'E' -> 'e' -> 'g'
    # 'I' -> 'i' -> 'k'
    # 'O' -> 'o' -> 'q'
    # 'U' -> 'u' -> 'w'
    assert encode('A') == 'c'
    assert encode('E') == 'g'
    assert encode('I') == 'k'
    assert encode('O') == 'q'
    assert encode('U') == 'w'

def test_consonants():
    # Consonants only swap case:
    assert encode('b') == 'B'
    assert encode('B') == 'b'
    assert encode('z') == 'Z'
    assert encode('Z') == 'z'

def test_empty_string():
    assert encode('') == ''
