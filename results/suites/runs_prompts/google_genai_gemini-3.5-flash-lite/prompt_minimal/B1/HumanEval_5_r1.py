import pytest
from solution import intersperse

def test_intersperse_empty():
    assert intersperse([], 4) == []

def test_intersperse_multiple():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]

def test_intersperse_single():
    assert intersperse([1], 4) == [1]

def test_intersperse_two():
    assert intersperse([1, 2], 4) == [1, 4, 2]
