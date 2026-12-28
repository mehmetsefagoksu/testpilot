from solution import words_string

def test_words_string_empty():
    assert words_string("") == []

def test_words_string_only_spaces():
    assert words_string("   ") == []

def test_words_string_only_commas():
    assert words_string(",,,") == []

def test_words_string_spaces_and_commas_mixed():
    assert words_string(" , , ") == []

def test_words_string_docstring_example_1():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]

def test_words_string_docstring_example_2():
    assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]

def test_words_string_only_spaces_separator():
    assert words_string("apple banana cherry") == ["apple", "banana", "cherry"]

def test_words_string_only_commas_separator():
    assert words_string("apple,banana,cherry") == ["apple", "banana", "cherry"]

def test_words_string_consecutive_separators():
    assert words_string("apple,,  banana, ,cherry") == ["apple", "banana", "cherry"]

def test_words_string_single_word():
    assert words_string("hello") == ["hello"]

def test_words_string_leading_and_trailing_separators():
    assert words_string(", hello, world, ") == ["hello", "world"]
