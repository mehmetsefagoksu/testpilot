from solution import encode


def test_encode_basic_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_encode_all_vowels_lowercase():
    # 'a' -> 'c' (swapcase -> 'C' ? Wait, let's trace:
    # 1. swapcase: 'a' becomes 'A'
    # 2. check if in vowels: 'A' is in vowels, so replace with chr(ord('A') + 2) = 'C'
    # Let's check all lowercase vowels:
    # 'a' (swap -> 'A' -> 'C')
    # 'e' (swap -> 'E' -> 'G')
    # 'i' (swap -> 'I' -> 'K')
    # 'o' (swap -> 'O' -> 'Q')
    # 'u' (swap -> 'U' -> 'W')
    assert encode('aeiou') == 'CGIKQW'


def test_encode_all_vowels_uppercase():
    # 'A' (swap -> 'a' -> 'c')
    # 'E' (swap -> 'e' -> 'g')
    # 'I' (swap -> 'i' -> 'k')
    # 'O' (swap -> 'o' -> 'q')
    # 'U' (swap -> 'u' -> 'w')
    assert encode('AEIOU') == 'cgikqw'


def test_encode_consonants_case_swapping():
    # 'b' -> 'B' (not a vowel)
    # 'B' -> 'b' (not a vowel)
    assert encode('bB') 'Bb'


def test_encode_mixed_consonants_and_vowels():
    # 'a' -> swap -> 'A' -> vowel -> 'C'
    # 'B' -> swap -> 'b' -> not vowel -> 'b'
    assert encode('aB') == 'Cb'


def test_encode_empty_string():
    assert encode('') == ''
