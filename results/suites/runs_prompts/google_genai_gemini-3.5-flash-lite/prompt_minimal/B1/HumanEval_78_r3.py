import pytest
from solution import hex_key

def test_examples():
    assert hex_key("AB") == 1
    assert hex_key("1077E") == 2
    assert hex_key("ABED1A33") == 4
    assert hex_key("123456789ABCDEF0") == 6
    assert hex_key("2020") == 2

def test_empty_string():
    assert hex_key("") == 0

def test_all_primes():
    assert hex_key("2357BD") == 6

def test_no_primes():
    assert hex_key("014689ACEF") == 0
