from solution import *


def test_docstring_example_ab():
    assert hex_key("AB") == 1


def test_docstring_example_1077e():
    assert hex_key("1077E") == 2


def test_docstring_example_abed1a33():
    assert hex_key("ABED1A33") == 4


def test_docstring_example_123456789abcdef0():
    assert hex_key("123456789ABCDEF0") == 6


def test_docstring_example_2020():
    assert hex_key("2020") == 2


def test_empty_string():
    assert hex_key("") == 0


def test_single_prime_digits():
    for digit in ("2", "3", "5", "7", "B", "D"):
        assert hex_key(digit) == 1


def test_single_non_prime_digits():
    for digit in ("0", "1", "4", "6", "8", "9", "A", "C", "E", "F"):
        assert hex_key(digit) == 0


def test_all_prime_digits():
    assert hex_key("2357BD") == 6


def test_all_non_prime_digits():
    assert hex_key("014689ACEF") == 0


def test_full_hex_digit_set():
    assert hex_key("0123456789ABCDEF") == 6


def test_repeated_prime_digits():
    assert hex_key("22222") == 5


def test_repeated_non_prime_digits():
    assert hex_key("00000") == 0


def test_mixed_case_sensitive_uppercase_only():
    # Uppercase letters are the documented input; only 'B' and 'D' are prime.
    assert hex_key("BDBDBD") == 6
    assert hex_key("ACEF") == 0


def test_zeros_and_primes_mixed():
    assert hex_key("0B0D0") == 2
    assert hex_key("1000") == 0


def test_long_string():
    num = "2357BD" * 10
    assert hex_key(num) == 60
