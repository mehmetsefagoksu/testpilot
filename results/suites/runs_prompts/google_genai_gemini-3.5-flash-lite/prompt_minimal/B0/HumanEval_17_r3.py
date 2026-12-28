import pytest
from solution import parse_music


def test_parse_music_docstring_example():
    music = 'o o| .| o| o| .| .| .| .| o o'
    expected = [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]
    assert parse_music(music) == expected


def test_parse_music_empty_string():
    assert parse_music('') == []


def test_parse_music_single_whole_note():
    assert parse_music('o') == [4]


def test_parse_music_single_half_note():
    assert parse_music('o|') == [2]


def test_parse_music_single_quarter_note():
    assert parse_music('.|') == [1]


def test_parse_music_multiple_spaces():
    music = 'o   o|    .|'
    assert parse_music(music) == [4, 2, 1]


def test_parse_music_unknown_note_raises_key_error():
    with pytest.raises(KeyError):
        parse_music('o X .|')
