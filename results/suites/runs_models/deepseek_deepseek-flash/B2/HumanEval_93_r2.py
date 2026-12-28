from solution import *


def test_docstring_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_empty_string():
    assert encode('') == ''


def test_lowercase_vowels():
    # a->c, e->g, i->k, o->q, u->w then uppercased by swapcase
    assert encode('a') == 'C'
    assert encode('e') == 'G'
    assert encode('i') == 'K'
    assert encode('o') == 'Q'
    assert encode('u') == 'W'


def test_uppercase_vowels():
    # A->c, E->g, I->k, O->q, U->w then lowercased by swapcase
    assert encode('A') == 'c'
    assert encode('E') == 'g'
    assert encode('I') == 'k'
    assert encode('O') == 'q'
    assert encode('U') == 'w'


def test_all_vowels_lowercase():
    assert encode('aeiou') == 'CGKQW'


def test_all_vowels_uppercase():
    assert encode('AEIOU') == 'cgkqw'


def test_consonants_just_swapcase():
    assert encode('bcdfg') == 'BCDFG'
    assert encode('BCDFG') == 'bcdfg'
    assert encode('xyz') == 'XYZ'


def test_y_is_not_a_vowel():
    assert encode('y') == 'Y'
    assert encode('Y') == 'y'


def test_single_word_mixed():
    assert encode('hello') == 'HGLLQ'


def test_sentence_with_spaces():
    assert encode('hello world') == 'HGLLQ WQRLD'


def test_punctuation_and_spaces_unchanged():
    assert encode('a b c') == 'C B C'
    assert encode('Hi!') == 'hK!'
    assert encode('... ') == '... '
    assert encode('  ') == '  '
    assert encode('A-B') == 'c-b'


def test_non_letter_characters_preserved():
    assert encode('123') == '123'
    assert encode('abc123XYZ') == 'CBC123xyz'


def test_alphabet():
    assert encode('abcdefghijklmnopqrstuvwxyz') == 'CBCDGFGHKJKLMNQPQRSTWVWXYZ'
    assert encode('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == 'cbcdgfghkjklmnqpqrstwvwxyz'


def test_long_message():
    text = 'This is a message'
    assert encode(text) == 'tHKS KS C MGSSCGG'
    assert encode(encode(text)) == 'Thks ks c mgsscgg'


def test_repeated_vowels():
    assert encode('aaaaa') == 'CCCCC'
    assert encode('AAAAA') == 'ccccc'
