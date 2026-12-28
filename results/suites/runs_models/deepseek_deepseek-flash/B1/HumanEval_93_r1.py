import pytest

from solution import *


def test_docstring_example_test():
    assert encode('test') == 'TGST'


def test_docstring_example_message():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_empty_string():
    assert encode('') == ''


def test_single_consonant():
    assert encode('b') == 'B'


def test_single_vowel_lowercase():
    # 'a' -> swapcase 'A' -> vowel -> 'C'
    assert encode('a') == 'C'


def test_single_vowel_uppercase():
    # 'A' -> swapcase 'a' -> vowel -> 'c'
    assert encode('A') == 'c'


def test_all_lowercase_vowels():
    assert encode('aeiou') == 'CGKQW'


def test_all_uppercase_vowels():
    assert encode('AEIOU') == 'cgkqw'


def test_consonant_uppercase_to_lowercase():
    assert encode('BCDFG') == 'bcdfg'


def test_alphabet_lowercase():
    # vowels a,e,i,o,u become c,g,k,q,w after swapping case
    assert encode('abcdefghijklmnopqrstuvwxyz') == 'CBCDGFGHKJKLMNQPQRSTWVWXYZ'


def test_alphabet_uppercase():
    assert encode('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == 'cbcdgfghkjklmnqpqrstwvwxyz'


def test_vowel_boundaries():
    # each vowel replaced by letter 2 positions ahead, case swapped
    assert encode('a') == 'C'
    assert encode('e') == 'G'
    assert encode('i') == 'K'
    assert encode('o') == 'Q'
    assert encode('u') == 'W'
    assert encode('A') == 'c'
    assert encode('E') == 'g'
    assert encode('I') == 'k'
    assert encode('O') == 'q'
    assert encode('U') == 'w'


def test_y_is_not_a_vowel():
    assert encode('yY') == 'Yy'


def test_repeated_vowels():
    assert encode('aaa') == 'CCC'


def test_mixed_case_word():
    assert encode('HeLLo') == 'hGllQ'


def test_preserves_non_letters():
    # spaces and digits are unaffected (only letters assumed, but untouched)
    assert encode('a1 b2') == 'C1 B2'


def test_output_is_string():
    assert isinstance(encode('hello'), str)


def test_idempotent_length():
    for s in ['', 'x', 'hello world', 'VOWELS']:
        assert len(encode(s)) == len(s)
