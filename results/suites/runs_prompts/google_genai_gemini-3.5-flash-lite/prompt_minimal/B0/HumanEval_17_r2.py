import pytest
from solution import parse_music


def test_parse_music_example():
    """Test the example provided in the docstring."""
    result = parse_music('o o| .| o| o| .| .| .| .| o o')
    assert result == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_parse_music_single_notes():
    """Test each type of note individually."""
    assert parse_music('o') == [4]
    assert parse_music('o|') == [2]
    assert parse_music('.|') == [1]


def test_parse_music_empty_string():
    """Test an empty string returns an empty list."""
    assert parse_music('') == []


def test_parse_music_multiple_spaces():
    """Test handling of multiple or extra spaces in the input string."""
    assert parse_music('o   o|    .|') == [4, 2, 1]


def test_parse_music_invalid_note():
    """Test that an invalid note raises a KeyError."""
    with pytest.raises(KeyError):
        parse_music('o X .|')
