import pytest
from solution import all_prefixes

def test_all_prefixes_normal():
    assert all_prefixes("abc") == ["a", "ab", "abc"]

def test_all_prefixes_empty():
    assert all_prefixes("") == []

def test_all_prefixes_single_char():
    assert all_prefixes("a") == ["a"]

def test_all_prefixes_longer():
    assert all_prefixes("hello") == ["h", "he", "hel", "hell", "hello"]
