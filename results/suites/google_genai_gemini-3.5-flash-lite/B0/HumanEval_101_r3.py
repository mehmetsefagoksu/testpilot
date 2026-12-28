from solution import words_string

def test_words_string_empty():
    assert words_string("") == []

def test_words_string_only_spaces():
    assert words_string("   ") == []

def test_words_string_only_commas():
    assert words_string(",,,") == []

def test_words_string_mixed_commas_and_spaces():
    assert words_string(" , , ") == []

def test_words_string_basic_spaces():
    assert words_string("Hi my name is John") == ["Hi", "my", "name", "is", "John"]

def test_words_string_basic_commas():
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_words_string_mixed_separators():
    assert words_string("Hello, world how,are you") == ["Hello", "world", "how", "are", "you"]

def test_words_string_multiple_consecutive_separators():
    assert words_string("apple,, banana  cherry, ,date") == ["apple", "banana", "cherry", "date"]

def test_words_string_single_word():
    assert words_string("Python") == ["Python"]
