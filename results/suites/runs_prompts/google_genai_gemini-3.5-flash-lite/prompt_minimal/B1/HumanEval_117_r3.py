import pytest
from solution import select_words

def test_examples():
    assert select_words("Mary had a little lamb", 4) == ["little"]
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]
    assert select_words("simple white space", 2) == []
    assert select_words("Hello world", 4) == ["world"]
    assert select_words("Uncle sam", 3) == ["Uncle"]

def test_empty_string():
    assert select_words("", 3) == []

def test_no_matching_words():
    assert select_words("a e i o u", 1) == []

def test_zero_consonants():
    assert select_words("a ae iou", 0) == ["a", "ae", "iou"]

def test_multiple_spaces():
    assert select_words("   Mary   had   a   ", 3) == ["Mary"]
