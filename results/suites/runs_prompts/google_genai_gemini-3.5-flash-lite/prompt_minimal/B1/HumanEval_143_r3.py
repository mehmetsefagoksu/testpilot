import pytest
from solution import words_in_sentence

def test_example_1():
    assert words_in_sentence("This is a test") == "is"

def test_example_2():
    assert words_in_sentence("lets go for swimming") == "go for"

def test_empty_string_or_whitespace():
    assert words_in_sentence("") == ""
    assert words_in_sentence("   ") == ""

def test_various_lengths():
    assert words_in_sentence("a to cat dogs apple") == "to cat apple"
