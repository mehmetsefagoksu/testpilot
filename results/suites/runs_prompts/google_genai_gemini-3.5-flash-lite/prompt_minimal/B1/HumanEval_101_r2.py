from solution import words_string

def test_examples():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_empty():
    assert words_string("") == []

def test_spaces_and_commas():
    assert words_string("a,b,c d,e") == ["a", "b", "c", "d", "e"]
