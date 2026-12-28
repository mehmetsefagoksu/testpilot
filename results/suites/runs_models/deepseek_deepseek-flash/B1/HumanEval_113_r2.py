from solution import *


def test_docstring_example_single():
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_docstring_example_multiple():
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


def test_empty_list():
    assert odd_count([]) == []


def test_single_zero():
    assert odd_count(['0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_all_even():
    assert odd_count(['2468', '0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]


def test_all_odd():
    assert odd_count(['13579']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_empty_string_in_list():
    assert odd_count(['']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_mixed_multiple_strings():
    assert odd_count(['123456789', '00', '7']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
    ]


def test_repeated_digits():
    assert odd_count(['111', '222', '333']) == [
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
    ]


def test_long_string_all_odd():
    s = '1' * 20
    assert odd_count([s]) == [
        "the number of odd elements 20n the str20ng 20 of the 20nput."
    ]


def test_length_matches_input():
    lst = ['1', '2', '3', '4', '5']
    assert len(odd_count(lst)) == len(lst)


def test_even_and_odd_digits_mixed():
    assert odd_count(['0123456789']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_input_not_mutated():
    lst = ['123', '45']
    odd_count(lst)
    assert lst == ['123', '45']
