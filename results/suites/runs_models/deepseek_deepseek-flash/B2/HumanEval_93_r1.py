import pytest
from solution import *


def test_docstring_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_empty_string():
    assert encode('') == ''


def test_single_vowels():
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


def test_all_vowels_lowercase():
    assert encode('aeiou') == 'CGKQW'


def test_all_vowels_uppercase():
    assert encode('AEIOU') == 'cgkqw'


def test_consonants_only_lowercase():
    assert encode('bcdfg') == 'BCDFG'


def test_consonants_only_uppercase():
    assert encode('BCDFG') == 'bcdfg'


def test_mixed_case_word():
    assert encode('Hello') == 'hGLLQ'
    assert encode('WORLD') == 'wqrld'


def test_spaces_preserved():
    assert encode('a b') == 'C B'
    assert encode('   ') == '   '


def test_case_only_swap():
    assert encode('aBcD') == 'CbCd'


def test_long_sentence():
    assert encode('The quick brown fox jumps over the lazy dog') == (
        'tHG QWKCK BRQWN FQX JWMPS QVGR THG LCZY DQG'
    )
