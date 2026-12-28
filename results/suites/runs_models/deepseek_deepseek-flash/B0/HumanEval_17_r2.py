from solution import *


def test_docstring_example():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_empty_string():
    assert parse_music('') == []


def test_single_whole_note():
    assert parse_music('o') == [4]


def test_single_half_note():
    assert parse_music('o|') == [2]


def test_single_quarter_note():
    assert parse_music('.|') == [1]


def test_all_whole_notes():
    assert parse_music('o o o o') == [4, 4, 4, 4]


def test_all_half_notes():
    assert parse_music('o| o| o|') == [2, 2, 2]


def test_all_quarter_notes():
    assert parse_music('.| .| .| .| .|') == [1, 1, 1, 1, 1]


def test_mixed_notes():
    assert parse_music('.| o o| .|') == [1, 4, 2, 1]


def test_multiple_spaces_are_ignored():
    assert parse_music('o   o|    .|') == [4, 2, 1]


def test_leading_and_trailing_spaces():
    assert parse_music('  o o| .|  ') == [4, 2, 1]


def test_only_spaces():
    assert parse_music('   ') == []


def test_longer_sequence():
    notes = 'o .| o| o .| .| o| o'
    assert parse_music(notes) == [4, 1, 2, 4, 1, 1, 2, 4]
