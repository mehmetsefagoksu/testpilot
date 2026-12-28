from solution import words_string


def test_example_comma_and_space():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_example_only_commas():
    assert words_string("One, two, three, four, five, six") == [
        "One",
        "two",
        "three",
        "four",
        "five",
        "six",
    ]


def test_empty_string():
    assert words_string("") == []


def test_only_spaces():
    assert words_string("   ") == []


def test_only_commas():
    assert words_string(",,,") == []


def test_mixed_separators():
    assert words_string("apple, banana  cherry,date") == [
        "apple",
        "banana",
        "cherry",
        "date",
    ]


def test_single_word():
    assert words_string("hello") == ["hello"]


def test_consecutive_separators():
    assert words_string("word1,,   word2") == ["word1", "word2"]
