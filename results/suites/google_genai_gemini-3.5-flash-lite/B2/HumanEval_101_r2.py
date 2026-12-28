from solution import words_string

def test_empty():
    assert words_string("") == []

def test_comma_and_space():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]

def test_only_commas():
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]
