from solution import *


def test_single_string_from_docstring():
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_two_strings_from_docstring():
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


def test_empty_list():
    assert odd_count([]) == []


def test_no_odd_digits():
    assert odd_count(['0', '2468', '00']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]


def test_all_odd_digits():
    assert odd_count(['5', '13579']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 5n the str5ng 5 of the 5nput.",
    ]


def test_empty_string_element():
    assert odd_count(['']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_mixed_lengths_and_counts():
    assert odd_count(['1', '12', '123', '1234']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
    ]


def test_repeated_zeros_and_nines():
    assert odd_count(['000', '999']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
    ]


def test_digit_nine_is_odd():
    assert odd_count(['9']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_digit_zero_is_even():
    assert odd_count(['0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_longer_string_count():
    assert odd_count(['13579'] * 2) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput.",
        "the number of odd elements 5n the str5ng 5 of the 5nput.",
    ]
