from solution import words_string

def test_empty_string():
    assert words_string("") == []

def test_example_one():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]

def test_example_two():
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_only_spaces():
    assert words_string("   ") == []

def test_only_commas():
    assert words_string(",,,") == []

def test_mixed_separators():
    assert words_string("apple,banana orange,pear") == ["apple", "banana", "orange", "pear"]

def test_single_word():
    assert words_string("hello") == ["hello"]

def test_multiple_consecutive_separators():
    assert words_string("a,,b   c") == ["a", "b", "c"]
