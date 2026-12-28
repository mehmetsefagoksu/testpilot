import pytest

from solution import odd_count


def test_docstring_example_single():
    assert odd_count(['1234567']) == ["the number of odd elements 4n the str4ng 4 of the 4nput."]


def test_docstring_example_multiple():
    assert odd_count(['3', '11111111']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


def test_empty_input_list():
    assert odd_count([]) == []


def test_single_zero():
    assert odd_count(['0']) == ["the number of odd elements 0n the str0ng 0 of the 0nput."]


def test_all_even_digits():
    assert odd_count(['2468']) == ["the number of odd elements 0n the str0ng 0 of the 0nput."]


def test_all_odd_digits():
    assert odd_count(['13579']) == ["the number of odd elements 5n the str5ng 5 of the 5nput."]


def test_zero_string_of_zeros():
    assert odd_count(['000']) == ["the number of odd elements 0n the str0ng 0 of the 0nput."]


def test_empty_string_element():
    assert odd_count(['']) == ["the number of odd elements 0n the str0ng 0 of the 0nput."]


def test_empty_string_among_others():
    assert odd_count(['', '1', '22']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]


def test_result_length_matches_input():
    lst = ['1', '2', '33', '4444', '55555']
    result = odd_count(lst)
    assert len(result) == len(lst)


def test_order_preserved():
    assert odd_count(['9', '0', '99', '00']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]


def test_pairs_of_digits():
    assert odd_count(['11', '22', '13', '79']) == [
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
    ]


def test_does_not_mutate_input():
    lst = ['123', '456']
    original = list(lst)
    odd_count(lst)
    assert lst == original


def test_returns_new_list_each_time():
    lst = ['1']
    first = odd_count(lst)
    second = odd_count(lst)
    assert first == second
    assert first is not second


def test_large_two_digit_count():
    s = '1' * 12
    assert odd_count([s]) == ["the number of odd elements 12n the str12ng 12 of the 12nput."]


def test_mixed_digits_counts():
    assert odd_count(['102', '9074', '5']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
    ]


def test_every_single_digit():
    assert odd_count(list('0123456789')) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
    ]


def test_all_output_strings_share_template():
    results = odd_count(['0', '1', '12', '1234'])
    for res in results:
        assert res.startswith("the number of odd elements ")
        assert res.endswith("nput.")
