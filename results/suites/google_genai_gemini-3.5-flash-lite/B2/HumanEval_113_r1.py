from solution import odd_count

def test_odd_count_example_1():
    res = odd_count(['1234567'])
    assert res == ["the number of odd elements 4n the str4ng 4 of the 4nput."]

def test_odd_count_example_2():
    res = odd_count(['3', '11111111'])
    assert res == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput."
    ]

def test_odd_count_empty_list():
    assert odd_count([]) == []

def test_odd_count_zero_odd_digits():
    res = odd_count(['24680'])
    assert res == ["the number of odd elements 0n the str0ng 0 of the 0nput."]
