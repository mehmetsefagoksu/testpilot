from solution import encode


def test_encode_example_1():
    assert encode('test') == 'TGST'


def test_encode_example_2():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_encode_all_lowercase_vowels():
    # 'a' -> 'c' (swapcase -> 'C' ? Wait, swapcase happens first)
    # Let's trace 'a':
    # 1. swapcase('a') -> 'A'
    # 2. 'A' is a vowel, replaced by chr(ord('A') + 2) -> 'C'
    # Wait, 'aeiouAEIOU':
    # 'a' -> swapcase -> 'A' -> replace -> 'C'
    # 'A' -> swapcase -> 'a' -> replace -> 'c'
    assert encode('aeiou') == 'CGKMO'


def test_encode_all_uppercase_vowels():
    assert encode('AEIOU') == 'cgkmo'


def test_encode_consonants_case_swapping():
    # 'b' -> swapcase -> 'B' (not a vowel)
    # 'B' -> swapcase -> 'b' (not a vowel)
    assert encode('bB') == 'Bb'


def test_encode_empty_string():
    assert encode('') == ''


def test_encode_mixed_letters():
    # 'Hello' -> hELLO -> h + E->G + L->l -> l -> O->Q => hGlLQ
    # Wait, let's trace 'Hello':
    # swapcase('Hello') -> 'hELLO'
    # 'h' -> 'h'
    # 'E' -> vowel (capital E), wait: vowels string has 'AEIOU'.
    # ord('E') + 2 -> 'G'
    # 'L' -> 'l'
    # 'L' -> 'l'
    # 'O' -> vowel (capital O) -> ord('O') + 2 -> 'Q'
    # Result: 'hGlLQ'
    assert encode('Hello') == 'hGlLQ'
