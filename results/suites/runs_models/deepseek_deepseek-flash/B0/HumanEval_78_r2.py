from solution import *


def test_examples():
    assert hex_key("AB") == 1
    assert hex_key("1077E") == 2
    assert hex_key("ABED1A33") == 4
    assert hex_key("123456789ABCDEF0") == 6
    assert hex_key("2020") == 2


def test_empty_string():
    assert hex_key("") == 0


def test_all_non_prime_digits():
    assert hex_key("014689CEF") == 0


def test_all_prime_digits():
    assert hex_key("2357BD") == 6


def test_single_prime_digits():
    for ch in "2357BD":
        assert hex_key(ch) == 1


def test_single_non_prime_digits():
    for ch in "014689ACEF":
        assert hex_key(ch) == 0


def test_uppercase_only_distinction():
    # Lowercase letters are not part of the prime set defined by the docstring
    assert hex_key("b") == 0
    assert hex_key("d") == 0
    assert hex_key("ab") == 0


def test_repeated_prime_digits():
    assert hex_key("2222") == 4
    assert hex_key("BBBB") == 4
    assert hex_key("DDDD") == 4
    assert hex_key("7777") == 4


def test_mixed_long_string():
    assert hex_key("0123456789ABCDEF") == 6
    assert hex_key("FEDCBA9876543210") == 6


def test_zero_padding():
    assert hex_key("000000") == 0
    assert hex_key("0002000") == 1


def test_boundary_six_is_not_prime():
    # 6 is not prime even though it sits between 5 and 7
    assert hex_key("6") == 0
    assert hex_key("565") == 2


def test_a_c_e_f_are_not_prime_digits():
    assert hex_key("ACEF") == 0
    assert hex_key("ABCDF") == 2
