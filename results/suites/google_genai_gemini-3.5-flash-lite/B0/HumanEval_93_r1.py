from solution import encode


def test_encode_example_1():
    assert encode('test') == 'TGST'


def test_encode_example_2():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_encode_empty_string():
    assert encode('') == ''


def test_encode_all_lowercase_vowels():
    # 'a' -> 'c' (swapcase -> 'C' ? Wait, swapcase happens first)
    # Let's trace 'a':
    # 1. swapcase('a') -> 'A'
    # 2. 'A' is in vowels -> replaced by chr(ord('A') + 2) -> 'C'
    # So 'a' becomes 'C'
    assert encode('aeiou') == 'CGKQW'


def test_encode_all_uppercase_vowels():
    # 'A' -> 'a' (swapcase) -> in vowels -> replaced by chr(ord('a') + 2) -> 'c'
    assert encode('AEIOU') == 'cgkqw'


def test_encode_consonants():
    # 'b' -> 'B' (swapcase), not a vowel
    assert encode('bcdfghjklmnpqrstvwxyz') == 'BCDFGHJKLMNPQRSTVWXYZ'.swapcase()


def test_encode_mixed_case():
    # 'AbC' -> 'aBc' (swapcase)
    # 'a' is a vowel -> 'c'
    # 'B' is not a vowel -> 'b'
    # 'c' is not a vowel -> 'C'
    assert encode('AbC') == 'cbC'
