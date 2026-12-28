from solution import words_string

def test_examples():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_empty_string():
    assert words_string("") == []

def test_only_spaces():
    assert words_string("   ") == []

def test_only_commas():
    assert words_string(",,,") == []

def test_mixed_separators():
    assert words_string("apple,banana citrus,date") == ["apple", "banana", "citrus", "date"]

def test_single_word():
    assert words_string("hello") == ["hello"]
    assert words_string("hello,") == ["hello"]
    assert words_string(",hello") == ["hello"]
