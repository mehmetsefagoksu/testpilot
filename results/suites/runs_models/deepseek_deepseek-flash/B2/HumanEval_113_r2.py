import pytest

from solution import *


def test_single_docstring_example():
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_two_docstring_example():
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


def test_empty_list():
    assert odd_count([]) == []


def test_zero_odd_digits():
    assert odd_count(['0', '2468', '000']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]


def test_all_odd_digits():
    assert odd_count(['5', '97531', '111']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 5n the str5ng 5 of the 5nput.",
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
    ]


def test_empty_string_element():
    assert odd_count(['']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_mixed_list_preserves_order():
    assert odd_count(['123', '0', '', '99', '24']) == [
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]


def test_all_digits_zero_through_nine():
    # 0..9 -> odd: 1,3,5,7,9 -> 5
    assert odd_count(['0123456789']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_digits_counted_per_character():
    # "13579" -> 5 odd digits; "24680" -> 0 odd digits
    assert odd_count(['13579', '24680']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]


def test_long_string():
    s = '1' * 10
    assert odd_count([s]) == [
        "the number of odd elements 10n the str10ng 10 of the 10nput."
    ]


def test_result_length_matches_input_length():
    lst = ['1', '22', '333', '4444']
    out = odd_count(lst)
    assert len(out) == len(lst)


def test_each_output_ends_with_period_and_prefix():
    out = odd_count(['9'])
    assert out[0].startswith("the number of odd elements ")
    assert out[0].endswith("nput.")


def test_output_format_is_exact_for_zero():
    assert odd_count(['0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]
