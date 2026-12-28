from solution import *


def test_single_string_all_digits():
    assert odd_count(['1234567']) == ["the number of odd elements 4n the str4ng 4 of the 4nput."]


def test_two_strings():
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


def test_empty_list():
    assert odd_count([]) == []


def test_zero_odd_digits():
    assert odd_count(['0']) == ["the number of odd elements 0n the str0ng 0 of the 0nput."]
    assert odd_count(['2468']) == ["the number of odd elements 0n the str0ng 0 of the 0nput."]


def test_all_odd_digits():
    assert odd_count(['13579']) == ["the number of odd elements 5n the str5ng 5 of the 5nput."]


def test_mixed_and_empty_string():
    assert odd_count(['', '1', '22', '123']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
    ]


def test_many_digits_two_digit_count():
    assert odd_count(['1' * 11]) == ["the number of odd elements 11n the str11ng 11 of the 11nput."]
