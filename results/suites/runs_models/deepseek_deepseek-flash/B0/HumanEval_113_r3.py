from solution import *


def test_single_string_with_four_odds():
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_docstring_example_two_strings():
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


def test_empty_list():
    assert odd_count([]) == []


def test_zero_odds_string():
    assert odd_count(["2468"]) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_all_odds_string():
    assert odd_count(["13579"]) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_empty_string_gives_zero():
    assert odd_count([""]) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_multiple_strings_mixed():
    assert odd_count(["0246", "1", "135", "2468"]) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]


def test_repeated_digits():
    assert odd_count(["1111", "2222", "9999", "0000"]) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 4n the str4ng 4 of the 4nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]


def test_long_string_counts_all_odd_digits():
    s = "1234567890" * 2  # digits 1..9 odd count = 5 per block, 2 blocks = 10
    assert odd_count([s]) == [
        "the number of odd elements 10n the str10ng 10 of the 10nput."
    ]


def test_result_length_matches_input():
    inp = ["1", "2", "3", "4"]
    assert len(odd_count(inp)) == 4


def test_returns_new_list():
    inp = ["7"]
    out = odd_count(inp)
    assert out == ["the number of odd elements 1n the str1ng 1 of the 1nput."]
    assert out is not inp
