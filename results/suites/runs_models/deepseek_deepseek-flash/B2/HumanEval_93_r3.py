from solution import *


def test_docstring_example_test():
    assert encode('test') == 'TGST'


def test_docstring_example_sentence():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_empty_string():
    assert encode('') == ''


def test_single_consonant():
    assert encode('b') == 'B'


def test_single_vowel():
    assert encode('a') == 'C'
    assert encode('e') == 'G'
    assert encode('i') == 'K'
    assert encode('o') == 'Q'
    assert encode('u') == 'W'


def test_uppercase_vowels():
    assert encode('A') == 'c'
    assert encode('E') == 'g'
    assert encode('I') == 'k'
    assert encode('O') == 'q'
    assert encode('U') == 'w'


def test_all_lowercase_letters():
    assert encode('abcdefghijklmnopqrstuvwxyz') == 'CBCDGFGHKJKLMNQPQRSTWVWXYZ'


def test_all_uppercase_letters():
    assert encode('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == 'cbcdgfghkjklmnqpqrstwvwxyz'


def test_case_swapped_consonants_only():
    assert encode('bcdfg') == 'BCDFG'
    assert encode('BCDFG') == 'bcdfg'


def test_mixed_case_words():
    assert encode('Hello') == 'hGLLQ'
    assert encode('WORLD') == 'wqrld'


def test_vowel_replacement_is_two_letters_ahead():
    assert encode('aeiou') == 'CGKQW'
    assert encode('AEIOU') == 'cgkqw'


def test_vowel_adjacent_to_consonant():
    assert encode('ab') == 'CB'
    assert encode('ba') == 'BC'
