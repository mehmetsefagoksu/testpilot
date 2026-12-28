from solution import *


def test_example_ab():
    assert hex_key("AB") == 1


def test_example_1077E():
    assert hex_key("1077E") == 2


def test_example_abed1a33():
    assert hex_key("ABED1A33") == 4


def test_example_all_digits():
    assert hex_key("123456789ABCDEF0") == 6


def test_example_2020():
    assert hex_key("2020") == 2


def test_empty_string():
    assert hex_key("") == 0


def test_single_prime_digits():
    for ch in ("2", "3", "5", "7", "B", "D"):
        assert hex_key(ch) == 1


def test_single_non_prime_digits():
    for ch in ("0", "1", "4", "6", "8", "9", "A", "C", "E", "F"):
        assert hex_key(ch) == 0


def test_all_non_prime():
    assert hex_key("014689ACEF") == 0


def test_all_prime():
    assert hex_key("2357BD") == 6


def test_repeated_prime_digit():
    assert hex_key("22222") == 5


def test_repeated_non_prime_digit():
    assert hex_key("000") == 0


def test_zeros_and_ones_prefix():
    assert hex_key("0011") == 0


def test_letters_only():
    assert hex_key("ABCDEF") == 2


def test_mixed_letters_and_digits():
    assert hex_key("BDF23579") == 6


def test_length_one_numeric():
    assert hex_key("0") == 0
    assert hex_key("1") == 0
