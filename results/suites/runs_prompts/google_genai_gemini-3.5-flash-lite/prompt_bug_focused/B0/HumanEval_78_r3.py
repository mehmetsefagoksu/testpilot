from solution import *

def test_empty_string():
    assert hex_key("") == 0

def test_no_primes():
    # 0, 1, 4, 6, 8, 9, A, C, E, F are not prime hex digits
    assert hex_key("01489ACEF") == 0

def test_all_primes():
    # 2, 3, 5, 7, B, D are prime hex digits
    assert hex_key("2357BD") == 6

def test_examples_from_docstring():
    assert hex_key("AB") == 1
    assert hex_key("1077E") == 2
    assert hex_key("ABED1A33") == 4
    assert hex_key("123456789ABCDEF0") == 6
    assert hex_key("2020") == 2

def test_lowercase_handling():
    # The docstring specifies symbols A-F are always uppercase,
    # but let's test that lowercase b/d/etc. are not matched (if not uppercase).
    assert hex_key("b") == 0
    assert hex_key("d") == 0
    assert hex_key("B") == 1
    assert hex_key("D") == 1

def test_single_characters():
    assert hex_key("2") == 1
    assert hex_key("3") == 1
    assert hex_key("5") == 1
    assert hex_key("7") == 1
    assert hex_key("B") == 1
    assert hex_key("D") == 1
    assert hex_key("A") == 0
    assert hex_key("C") == 0
    assert hex_key("E") == 0
    assert hex_key("F") == 0

def test_repeated_primes():
    assert hex_key("22335577BBDD") == 12
