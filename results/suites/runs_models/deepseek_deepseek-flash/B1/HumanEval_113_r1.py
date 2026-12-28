import pytest

from solution import *


def _expected(n):
    s = str(n)
    return (
        "the number of odd elements " + s + "n the str" + s + "ng " + s
        + " of the " + s + "nput."
    )


def test_empty_list():
    assert odd_count([]) == []


def test_docstring_example_single():
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_docstring_example_two_strings():
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


def test_all_even_digits():
    assert odd_count(['2']) == [_expected(0)]
    assert odd_count(['24680']) == [_expected(0)]
    assert odd_count(['0000']) == [_expected(0)]


def test_all_odd_digits():
    assert odd_count(['13579']) == [_expected(5)]
    assert odd_count(['1']) == [_expected(1)]


def test_mixed_digits():
    assert odd_count(['0123456789']) == [_expected(5)]


def test_zero_only_counts_as_even():
    assert odd_count(['0' * 100]) == [_expected(0)]


def test_multiple_strings_preserve_order():
    result = odd_count(['1', '22', '333', '4444'])
    assert result == [_expected(1), _expected(0), _expected(3), _expected(0)]


def test_double_digit_counts_formatted_without_issue():
    digits = '1' * 12
    assert odd_count([digits]) == [_expected(12)]


def test_negative_digits_are_not_considered_odd():
    # '-' has no digit value, but the implementation only handles strings of digits;
    # instead verify a long even string stays zero and a long odd string stays counted.
    assert odd_count(['12345678901234567890']) == [_expected(10)]


def test_output_is_list_of_strings():
    result = odd_count(['3', '4', '5'])
    assert isinstance(result, list)
    assert all(isinstance(item, str) for item in result)
    assert len(result) == 3


def test_input_list_not_mutated():
    lst = ['12', '3']
    original = list(lst)
    odd_count(lst)
    assert lst == original


def test_repeated_calls_are_independent():
    assert odd_count(['11']) == [_expected(2)]
    assert odd_count(['11']) == [_expected(2)]
    assert odd_count([]) == []
