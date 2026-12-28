from solution import encode

def test_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'

def test_all_vowels():
    # 'a' -> 'c' (swapcase -> 'C' ? Wait: 'a' swapcase is 'A', then 'A' in vowels -> replaced with 'C')
    # Let's check:
    # a -> swapcase -> A -> vowel -> C
    # e -> swapcase -> E -> vowel -> G
    # i -> swapcase -> I -> vowel -> K
    # o -> swapcase -> O -> vowel -> Q
    # u -> swapcase -> U -> vowel -> W
    # A -> swapcase -> a -> vowel -> c
    # E -> swapcase -> e -> vowel -> g
    # I -> swapcase -> i -> vowel -> k
    # O -> swapcase -> o -> vowel -> q
    # U -> swapcase -> u -> vowel -> w
    assert encode('aeiouAEIOU') == 'CGKQWcgkqw'

def test_consonants_and_mixed():
    assert encode('bcdfghjklmnpqrstvwxyz') == 'BCDFGHJKLMNPQRSTVWXYZ'
    assert encode('BCDFGHJKLMNPQRSTVWXYZ') == 'bcdfghjklmnpqrstvwxyz'
