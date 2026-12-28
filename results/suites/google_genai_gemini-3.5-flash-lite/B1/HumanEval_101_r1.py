from solution import words_string

def test_examples():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_empty():
    assert words_string("") == []

def test_only_commas_or_spaces():
    assert words_string(",,,   ,") == []
    assert words_string("   ") == []

def test_single_word():
    assert words_string("Hello") == ["Hello"]

def test_multiple_separators():
    assert words_string("apple,banana,orange") == ["apple", "banana", "orange"]
    assert words_string("apple  banana   orange") == ["apple", "banana", "orange"]
    assert words_string("apple, banana  orange,pear") == ["apple", "banana", "orange", "pear"]
