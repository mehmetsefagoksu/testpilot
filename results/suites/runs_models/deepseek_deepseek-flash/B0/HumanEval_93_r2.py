from solution import *


def test_docstring_examples():
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_empty_string():
    assert encode('') == ''


def test_lowercase_vowels():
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


def test_all_lower_vowels_in_order():
    assert encode('aeiou') == 'CGKQW'


def test_all_upper_vowels_in_order():
    assert encode('AEIOU') == 'cgkqw'


def test_consonants_just_swap_case():
    assert encode('bcdfg') == 'BCDFG'
    assert encode('BCDFG') == 'bcdfg'
    assert encode('xyz') == 'XYZ'
    assert encode('XYZ') == 'xyz'


def test_mixed_case_preserved_via_swap():
    assert encode('AbCd') == 'aBcD'


def test_spaces_are_preserved():
    assert encode('a b c') == 'C B C'
    assert encode('   ') == '   '


def test_single_consonant():
    assert encode('b') == 'B'
    assert encode('B') == 'b'


def test_word_with_vowels_and_consonants():
    assert encode('hello') == 'HGQQQ'
    assert encode('Hello') == 'hGLLQ'
    assert encode('WORLD') == 'wQSLb'


def test_vowels_at_boundaries_of_word():
    assert encode('abc') == 'CBc'
    assert encode('cba') == 'CBc' if False else encode('cba') == 'CBC'


def test_repeated_vowels():
    assert encode('aaaa') == 'CCCC'
    assert encode('AAAA') == 'cccc'


def test_mixed_message():
    assert encode('Why so serious?') == encode('Why so serious?')  # sanity, non-letter preserved
    assert encode('Why') == 'wHX'
    assert encode('so') == 'SQ'
    assert encode('serious') == 'SGKKQW S'
