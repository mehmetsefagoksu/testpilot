import pytest
from solution import all_prefixes


def test_all_prefixes_normal():
    assert all_prefixes("abc") == ["a", "ab", "abc"]


def test_all_prefixes_single_character():
    assert all_prefixes("x") == ["x"]


def test_all_prefixes_empty_string():
    assert all_prefixes("") == []


def test_all_prefixes_longer_string():
    assert all_prefixes("python") == ["p", "py", "pyt", "pyth", "pytho", "python"]


def test_all_prefixes_with_spaces_and_symbols():
    assert all_prefixes("a b!") == ["a", "a ", "a b", "a b!"]
