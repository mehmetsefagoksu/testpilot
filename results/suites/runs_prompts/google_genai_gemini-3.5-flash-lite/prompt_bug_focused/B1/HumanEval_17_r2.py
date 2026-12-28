from solution import parse_music
import pytest

def test_example():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]

def test_empty_string():
    assert parse_music('') == []

def test_whitespace_only():
    assert parse_music('   ') == []

def test_multiple_spaces():
    assert parse_music('o   o|    .|') == [4, 2, 1]

def test_individual_notes():
    assert parse_music('o') == [4]
    assert parse_music('o|') == [2]
    assert parse_music('.|') == [1]

def test_invalid_note():
    with pytest.raises(KeyError):
        parse_music('invalid')
