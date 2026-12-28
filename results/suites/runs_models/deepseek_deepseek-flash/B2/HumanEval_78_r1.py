from solution import *


def test_example_AB():
    assert hex_key("AB") == 1


def test_example_1077E():
    assert hex_key("1077E") == 2


def test_example_ABED1A33():
    assert hex_key("ABED1A33") == 4


def test_example_all_digits():
    assert hex_key("123456789ABCDEF0") == 6


def test_example_2020():
    assert hex_key("2020") == 2


def test_empty_string():
    assert hex_key("") == 0


def test_single_prime_digits():
    for d in ("2", "3", "5", "7", "B", "D"):
        assert hex_key(d) == 1


def test_single_non_prime_digits():
    for d in ("0", "1", "4", "6", "8", "9", "A", "C", "E", "F"):
        assert hex_key(d) == 0


def test_all_prime_digits():
    assert hex_key("2357BD") == 6


def test_all_non_prime_digits():
    assert hex_key("014689ACEF") == 0


def test_lowercase_not_counted():
    assert hex_key("abcd") == 0


def test_repeated_digits():
    assert hex_key("2222") == 4


def test_zeroes_only():
    assert hex_key("000") == 0


def test_long_string():
    assert hex_key("2357BD" * 10) == 60
