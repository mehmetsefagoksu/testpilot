from solution import *


def test_encode_example_test():
    assert encode('test') == 'TGST'


def test_encode_example_sentence():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_encode_empty_string():
    assert encode('') == ''


def test_encode_single_vowel_lowercase():
    assert encode('a') == 'C'
    assert encode('e') == 'G'
    assert encode('i') == 'K'
    assert encode('o') == 'Q'
    assert encode('u') == 'W'


def test_encode_single_vowel_uppercase():
    assert encode('A') == 'c'
    assert encode('E') == 'g'
    assert encode('I') == 'k'
    assert encode('O') == 'q'
    assert encode('U') == 'w'


def test_encode_all_vowels_lowercase():
    assert encode('aeiou') == 'CGKQW'


def test_encode_all_vowels_uppercase():
    assert encode('AEIOU') == 'cgkqw'


def test_encode_consonants_lowercase():
    assert encode('bcdfg') == 'BCDFG'


def test_encode_consonants_uppercase():
    assert encode('BCDFG') == 'bcdfg'


def test_encode_alphabet():
    assert encode('abcdefghijklmnopqrstuvwxyz') == 'CBEDGFIHKJMLONQPSRUTWVYXZ'


def test_encode_uppercase_alphabet():
    assert encode('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == 'cbedgfihkjmlonqpsrutwvyxz'


def test_encode_mixed_case_word():
    assert encode('Hello') == 'hGLLQ'


def test_encode_no_letters_changed_for_y():
    # y is not a vowel
    assert encode('y') == 'Y'
    assert encode('Y') == 'y'


def test_encode_case_swapped_everywhere():
    assert encode('x') == 'X'
    assert encode('X') == 'x'
    assert encode('q') == 'Q'


def test_encode_spaces_preserved():
    assert encode('a b c') == 'C B C'


def test_encode_multiple_words():
    assert encode('Python is fun') == 'pYTHQN KS FWN'


def test_encode_vowels_at_boundaries():
    assert encode('aeiouAEIOU') == 'CGKQWcgkqw'


def test_encode_repeated_vowels():
    assert encode('aaa') == 'CCC'
    assert encode('AAA') == 'ccc'
    assert encode('aA') == 'Cc'
