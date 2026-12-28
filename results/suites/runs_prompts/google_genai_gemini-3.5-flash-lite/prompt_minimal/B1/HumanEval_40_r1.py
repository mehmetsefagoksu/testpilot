import pytest
from solution import triples_sum_to_zero

def test_example_1():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False

def test_example_2():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True

def test_example_3():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False

def test_example_4():
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True

def test_example_5():
    assert triples_sum_to_zero([1]) is False

def test_empty_list():
    assert triples_sum_to_zero([]) is False

def test_two_elements():
    assert triples_sum_to_zero([0, 0]) is False

def test_three_elements_sum_zero():
    assert triples_sum_to_zero([-1, 0, 1]) is True

def test_three_elements_no_zero():
    assert triples_sum_to_zero([1, 2, 3]) is False
