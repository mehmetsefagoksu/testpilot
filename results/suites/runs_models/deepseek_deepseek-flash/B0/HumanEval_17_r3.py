import pytest
from solution import *


def test_docstring_example():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_empty_string():
    assert parse_music('') == []


def test_whitespace_only():
    assert parse_music('   ') == []


def test_single_whole_note():
    assert parse_music('o') == [4]


def test_single_half_note():
    assert parse_music('o|') == [2]


def test_single_quarter_note():
    assert parse_music('.|') == [1]


def test_all_whole_notes():
    assert parse_music('o o o') == [4, 4, 4]


def test_all_half_notes():
    assert parse_music('o| o| o|') == [2, 2, 2]


def test_all_quarter_notes():
    assert parse_music('.| .| .|') == [1, 1, 1]


def test_leading_and_trailing_spaces():
    assert parse_music(' o o| ') == [4, 2]


def test_multiple_spaces_between_notes():
    assert parse_music('o   o|    .|') == [4, 2, 1]


def test_mixed_order():
    assert parse_music('.| o| o') == [1, 2, 4]


def test_long_sequence():
    notes = 'o o| .| ' * 5
    expected = [4, 2, 1] * 5
    assert parse_music(notes.strip()) == expected


def test_single_quarter_with_space():
    assert parse_music(' .| ') == [1]
