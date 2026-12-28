from solution import encode

def test_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_single_lowercase_vowels():
    # 'a' -> swapcase -> 'A' (vowel) -> 'C'
    assert encode('a') == 'C'
    # 'e' -> swapcase -> 'E' (vowel) -> 'G'
    assert encode('e') == 'G'
    # 'i' -> swapcase -> 'I' (vowel) -> 'K'
    assert encode('i') == 'K'
    # 'o' -> swapcase -> 'O' (vowel) -> 'Q'
    assert encode('o') == 'Q'
    # 'u' -> swapcase -> 'U' (vowel) -> 'W'
    assert encode('u') == 'W'

def test_single_uppercase_vowels():
    # 'A' -> swapcase -> 'a' (vowel) -> 'c'
    assert encode('A') == 'c'
    # 'E' -> swapcase -> 'e' (vowel) -> 'g'
    assert encode('E') == 'g'
    # 'I' -> swapcase -> 'i' (vowel) -> 'k'
    assert encode('I') == 'k'
    # 'O' -> swapcase -> 'o' (vowel) -> 'q'
    assert encode('O') == 'q'
    # 'U' -> swapcase -> 'u' (vowel) -> 'w'
    assert encode('U') == 'w'

def test_consonants():
    # 'b' -> swapcase -> 'B' (not in vowels) -> 'B'
    assert encode('b') == 'B'
    # 'B' -> swapcase -> 'b' (not in vowels) -> 'b'
    assert encode('B') == 'b'
    # 'z' -> swapcase -> 'Z' -> 'Z'
    assert encode('z') == 'Z'
    # 'Z' -> swapcase -> 'z' -> 'z'
    assert encode('Z') == 'z'

def test_empty_string():
    assert encode('') == ''
