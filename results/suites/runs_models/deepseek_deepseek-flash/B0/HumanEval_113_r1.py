import pytest

from solution import *


def test_single_string_seven_digits():
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_example_two_strings():
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


def test_empty_list():
    assert odd_count([]) == []


def test_string_with_no_odd_digits():
    assert odd_count(['2']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_string_with_all_even_digits():
    assert odd_count(['24680']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_string_with_zero_only():
    assert odd_count(['0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_string_with_all_odd_digits():
    assert odd_count(['13579']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_zeros_and_odds_mixed():
    assert odd_count(['000111']) == [
        "the number of odd elements 3n the str3ng 3 of the 3nput."
    ]


def test_multiple_strings_preserves_order():
    result = odd_count(['0', '1', '12', '123', '1234'])
    assert result == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
    ]


def test_empty_string():
    assert odd_count(['']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_long_string_count():
    s = '123456789' * 2  # 10 odd digits total
    assert odd_count([s]) == [
        "the number of odd elements 10n the str10ng 10 of the 10nput."
    ]


def test_many_strings():
    strings = ['1', '22', '333', '4444']
    assert odd_count(strings) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]
