import pytest
from solution import words_in_sentence

@pytest.mark.parametrize(
    "sentence, expected",
    [
        ("This is a test", "is"),
        ("lets go for swimming", "go for"),
        ("a bb ccc dddd eeeee", "a bb ccc eeeee"), # lengths: 1 (prime), 2 (prime), 3 (prime), 4 (not prime), 5 (prime)
        ("python code", "python code"),             # lengths: 6 (not prime), 4 (not prime) -> ""
        ("i am fine", "i am"),                    # lengths: 1, 2, 4 -> "i am"
        ("to be or not to be", "to be or be"),      # lengths: 2, 2, 2, 3, 2, 2 -> "to be or be"
    ],
)
def test_words_in_sentence(sentence, expected):
    assert words_in_sentence(sentence) == expected


def test_empty_result():
    # Words with lengths that are not prime (e.g., 4, 6)
    assert words_in_sentence("test code") == ""


def test_single_word_prime():
    assert words_in_sentence("go") == "go"


def test_single_word_non_prime():
    assert words_in_sentence("test") == ""
