import pytest
from solution import encode


def test_encode_basic_test():
    assert encode('test') == 'TGST'


def test_encode_complex_message():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_encode_all_vowels():
    # 'a' -> 'c' (swapcase -> 'C' ? Wait, swapcase happens first, 
    # so 'a' becomes 'A', then 'A' is replaced by chr(ord('A') + 2) = 'C'?)
    # Let's trace 'a':
    # 1. swapcase('a') -> 'A'
    # 2. 'A' is in vowels ('aeiouAEIOU')
    # 3. vowels_replace['A'] -> chr(ord('A') + 2) -> 'C'
    # Let's trace 'A':
    # 1. swapcase('A') -> 'a'
    # 2. 'a' is in vowels
    # 3. vowels_replace['a'] -> chr(ord('a') + 2) -> 'c'
    assert encode('aeiou') == 'CGKQW'
    assert encode('AEIOU') == 'cgkqw'


def test_encode_consonants_only():
    # 'bcdf' -> swapcase -> 'BCDF' (not vowels, remain unchanged)
    assert encode('bcdf') == 'BCDF'
    assert encode('BCDF') == 'bcdf'


def test_encode_empty_string():
    assert encode('') == ''


def test_encode_mixed_case():
    # 'TeSt' -> swapcase -> 'tEsT'
    # 't' -> 't'
    # 'E' -> 'G' (since 'E' -> swapcase -> 'e' -> replace with 'g'?) 
    # Wait! Let's re-verify the implementation:
    # `message = message.swapcase()`
    # `return ''.join([vowels_replace[i] if i in vowels else i for i in message])`
    # For 'TeSt':
    # 1. swapcase('TeSt') -> 'tEsT'
    # 2. Iterate over 'tEsT':
    #    - 't' -> not vowel -> 't'
    #    - 'E' -> in vowels ('AEIOU') -> vowels_replace['E'] -> chr(ord('E') + 2) -> 'G'
    #    - 's' -> not vowel -> 's'
    #    - 'T' -> not vowel -> 'T'
    # Result: 'tGsT'
    assert encode('TeSt') == 'tGsT'
