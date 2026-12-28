from solution import words_string

def test_empty_string():
    assert words_string("") == []

def test_example_1():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]

def test_example_2():
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_spaces_and_commas():
    assert words_string("a,b,c d e") == ["a", "b", "c", "d", "e"]

def test_multiple_separators():
    assert words_string("apple,, banana  cherry") == ["apple", "banana", "cherry"]

def test_single_word():
    assert words_string("Hello") == ["Hello"]

def test_only_separators():
    assert words_string(", , ,  ") == []
