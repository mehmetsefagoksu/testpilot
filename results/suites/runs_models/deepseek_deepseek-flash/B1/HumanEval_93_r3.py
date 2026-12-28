from solution import *


def test_docstring_example_test():
    assert encode('test') == 'TGST'


def test_docstring_example_sentence():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_empty_string():
    assert encode('') == ''


def test_single_lowercase_consonant():
    assert encode('a') == 'C'   # a -> swapcase 'A' -> vowel replace 'C'
    assert encode('b') == 'B'
    assert encode('z') == 'Z'


def test_single_uppercase_letter():
    assert encode('A') == 'c'
    assert encode('B') == 'b'
    assert encode('Z') == 'z'


def test_all_lowercase_vowels():
    assert encode('aeiou') == 'CGKQW'
    # a->A->C, e->E->G, i->I->K, o->O->Q, u->U->W


def test_all_uppercase_vowels():
    assert encode('AEIOU') == 'cgkqw'


def test_case_swapping_only():
    assert encode('bcdfg') == 'BCDFG'
    assert encode('BCDFG') == 'bcdfg'


def test_mixed_case_word():
    assert encode('Hello') == 'hGLLQ'
    # H -> h, e -> E -> G, l -> L, l -> L, o -> O -> Q


def test_spaces_preserved():
    assert encode('a b') == 'C B'
    assert encode('   ') == '   '


def test_longer_sentence():
    assert encode('The quick brown fox') == 'tHG QWKCK BRQWN FQX'


def test_full_alphabet_lowercase():
    assert encode('abcdefghijklmnopqrstuvwxyz') == 'CBCDGFGHKJKLMNQPQRSTWVWXYZ'


def test_full_alphabet_uppercase():
    assert encode('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == 'cbcdgfghkjklmnqpqrstwvwxyz'


def test_each_letter_individual():
    expected = ''
    for ch in 'abcdefghijklmnopqrstuvwxyz':
        up = ch.upper()
        expected += chr(ord(up) + 2) if up in 'AEIOU' else up
    assert encode('abcdefghijklmnopqrstuvwxyz') == expected
    assert encode('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == expected.lower()


def test_uppercase_vowel_followed_by_two_places():
    # each vowel is swapped to uppercase/lowercase then shifted by two
    assert encode('aEiOu') == 'CgKqW'


def test_repeated_vowels():
    assert encode('aaaa') == 'CCCC'
    assert encode('AAAA') == 'cccc'
