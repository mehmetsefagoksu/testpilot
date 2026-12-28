import pytest
from solution import odd_count

def test_odd_count_example_1():
    result = odd_count(['1234567'])
    expected = ["the number of odd elements 4n the str4ng 4 of the 4nput."]
    assert result == expected

def test_odd_count_example_2():
    result = odd_count(['3', '11111111'])
    expected = [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput."
    ]
    assert result == expected

def test_odd_count_all_even():
    result = odd_count(['2468', '0000'])
    expected = [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]
    assert result == expected

def test_odd_count_empty_list():
    result = odd_count([])
    expected = []
    assert result == expected

def test_odd_count_mixed_digits():
    result = odd_count(['135', '246', '9'])
    expected = [
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]
    assert result == expected
