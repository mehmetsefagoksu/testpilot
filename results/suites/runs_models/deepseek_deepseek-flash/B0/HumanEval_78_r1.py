from solution import *


def test_docstring_examples():
    assert hex_key("AB") == 1
    assert hex_key("1077E") == 2
    assert hex_key("ABED1A33") == 4
    assert hex_key("123456789ABCDEF0") == 6
    assert hex_key("2020") == 2


def test_empty_string():
    assert hex_key("") == 0


def test_all_prime_digits():
    assert hex_key("2357BD") == 6


def test_all_non_prime_digits():
    assert hex_key("014689ACEF") == 0


def test_single_prime_digits():
    for ch in "2357BD":
        assert hex_key(ch) == 1


def test_single_non_prime_digits():
    for ch in "014689ACEF":
        assert hex_key(ch) == 0


def test_lowercase_letters_not_counted():
    # hex_key only counts uppercase letters per the note in the docstring
    assert hex_key("bd") == 0
    assert hex_key("bD") == 1


def test_repeated_digits():
    assert hex_key("22222") == 5
    assert hex_key("BBBB") == 4
    assert hex_key("DDDD") == 4
    assert hex_key("1111") == 0


def test_boundary_ten_which_is_not_hex_digit():
    # Decimal 11 (B) is prime, 13 (D) is prime; C, E, F are not
    assert hex_key("C") == 0
    assert hex_key("E") == 0
    assert hex_key("F") == 0
    assert hex_key("B") == 1
    assert hex_key("D") == 1


def test_full_hex_alphabet_order():
    # "0123456789ABCDEF": primes among these are 2,3,5,7,B,D -> 6
    assert hex_key("0123456789ABCDEF") == 6
    assert hex_key("FEDCBA9876543210") == 6


def test_mixed_case_and_digits():
    assert hex_key("1A2B3C4D5E6F") == 4
