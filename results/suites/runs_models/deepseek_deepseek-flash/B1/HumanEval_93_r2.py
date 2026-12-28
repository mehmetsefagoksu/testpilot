from solution import *


def test_example_test():
    assert encode('test') == 'TGST'


def test_example_message():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_empty_string():
    assert encode('') == ''


def test_single_consonant():
    assert encode('b') == 'B'


def test_single_vowel_lowercase():
    assert encode('a') == 'C'
    assert encode('e') == 'G'
    assert encode('i') == 'K'
    assert encode('o') == 'Q'
    assert encode('u') == 'W'


def test_single_vowel_uppercase():
    assert encode('A') == 'c'
    assert encode('E') == 'g'
    assert encode('I') == 'k'
    assert encode('O') == 'q'
    assert encode('U') == 'w'


def test_all_vowels_lowercase():
    assert encode('aeiou') == 'CGKQW'


def test_all_vowels_uppercase():
    assert encode('AEIOU') == 'cgkqw'


def test_case_swapping_consonants():
    assert encode('bcdfg') == 'BCDFG'
    assert encode('BCDFG') == 'bcdfg'


def test_mixed_case_word():
    assert encode('HeLLo') == 'hGllQ'


def test_single_letter_alphabet():
    assert encode('a') == 'C'
    assert encode('z') == 'Z'


def test_word_with_y_as_consonant():
    # 'y' is not a vowel here, so only case swap applies
    assert encode('y') == 'Y'
    assert encode('Y') == 'y'
    assert encode('rhythm') == 'RHYTHM'


def test_repeated_vowels():
    assert encode('aaaa') == 'CCCC'
    assert encode('AAAA') == 'cccc'


def test_alternating_case():
    assert encode('aBcDe') == 'CbCdG'


def test_sentence_with_punctuation_preserved():
    assert encode('Hello, World!') == 'hGLLQ, wQRLD!'


def test_long_sentence_mixed():
    assert encode('The Quick Brown Fox Jumps Over The Lazy Dog') == (
        'tHG qWKCK bRQWN fQX jWMPS qVGR tHG lCZY dQG'
    )
