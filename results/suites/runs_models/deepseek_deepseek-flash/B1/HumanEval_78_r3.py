import pytest

from solution import *


def test_example_ab():
    assert hex_key("AB") == 1


def test_example_1077E():
    assert hex_key("1077E") == 2


def test_example_ABED1A33():
    assert hex_key("ABED1A33") == 4


def test_example_123456789ABCDEF0():
    assert hex_key("123456789ABCDEF0") == 6


def test_example_2020():
    assert hex_key("2020") == 2


def test_empty_string():
    assert hex_key("") == 0


def test_single_prime_digit():
    assert hex_key("2") == 1
    assert hex_key("3") == 1
    assert hex_key("5") == 1
    assert hex_key("7") == 1
    assert hex_key("B") == 1
    assert hex_key("D") == 1


def test_single_non_prime_digit():
    assert hex_key("0") == 0
    assert hex_key("1") == 0
    assert hex_key("4") == 0
    assert hex_key("6") == 0
    assert hex_key("8") == 0
    assert hex_key("9") == 0
    assert hex_key("A") == 0
    assert hex_key("C") == 0
    assert hex_key("E") == 0
    assert hex_key("F") == 0


def test_all_prime_digits():
    assert hex_key("2357BD") == 6


def test_all_non_prime_digits():
    assert hex_key("014689ACEF") == 0


def test_repeated_digits():
    assert hex_key("2222") == 4
    assert hex_key("BBBB") == 4
    assert hex_key("DDDD") == 4
    assert hex_key("777777") == 6


def test_all_hex_digits_once():
    assert hex_key("0123456789ABCDEF") == 6


def test_leading_zeros_counted():
    assert hex_key("0023") == 2
    assert hex_key("000000") == 0


def test_uppercase_letters_not_prime_in_hex():
    assert hex_key("ACEF") == 0
    assert hex_key("BCDF") == 2


def test_long_string():
    assert hex_key("2357BD" * 10) == 60
    assert hex_key("ACEF0146" * 5) == 0


def test_case_of_input_preserved_behavior_lowercase_not_counted():
    # Only uppercase hex letters are documented as prime contributors.
    assert hex_key("bd") == 0


def test_count_with_mixed_content():
    assert hex_key("3B2D1F0E") == 4
    assert hex_key("FEDCBA9876543210") == 6
