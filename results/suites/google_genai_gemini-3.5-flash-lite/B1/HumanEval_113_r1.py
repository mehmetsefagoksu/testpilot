from solution import odd_count

def test_odd_count_example_1():
    assert odd_count(['1234567']) == ["the number of odd elements 4n the str4ng 4 of the 4nput."]

def test_odd_count_example_2():
    assert odd_count(['3',"11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput."
    ]

def test_odd_count_empty_list():
    assert odd_count([]) == []

def test_odd_count_all_even_digits():
    assert odd_count(['2468']) == ["the number of odd elements 0n the str0ng 0 of the 0nput."]

def test_odd_count_all_odd_digits():
    assert odd_count(['13579']) == ["the number of odd elements 5n the str5ng 5 of the 5nput."]

def test_odd_count_empty_string():
    assert odd_count(['']) == ["the number of odd elements 0n the str0ng 0 of the 0nput."]
