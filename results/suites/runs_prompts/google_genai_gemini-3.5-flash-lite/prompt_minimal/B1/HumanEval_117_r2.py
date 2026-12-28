import pytest
from solution import select_words

def test_example_1():
    assert select_words("Mary had a little lamb", 4) == ["little"]

def test_example_2():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]

def test_example_3():
    assert select_words("simple white space", 2) == []

def test_example_4():
    assert select_words("Hello world", 4) == ["world"]

def test_example_5():
    assert select_words("Uncle sam", 3) == ["Uncle"]

def test_empty_string():
    assert select_words("", 3) == []

def test_zero_consonants():
    assert select_words("a e i o u", 0) == ["a", "e", "i", "o", "u"]

def test_multiple_spaces():
    assert select_words("   Mary   had   ", 3) == ["Mary"]
