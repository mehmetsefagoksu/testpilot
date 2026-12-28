import pytest
from solution import parse_music


def test_docstring_example():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_empty_string():
    assert parse_music('') == []


def test_only_spaces():
    assert parse_music('   ') == []


def test_single_whole_note():
    assert parse_music('o') == [4]


def test_single_half_note():
    assert parse_music('o|') == [2]


def test_single_quarter_note():
    assert parse_music('.|') == [1]


def test_only_whole_notes():
    assert parse_music('o o o') == [4, 4, 4]


def test_only_quarter_notes():
    assert parse_music('.| .| .| .|') == [1, 1, 1, 1]


def test_only_half_notes():
    assert parse_music('o| o|') == [2, 2]


def test_mixed_sequence():
    assert parse_music('o| o .|') == [2, 4, 1]


def test_extra_spaces_are_skipped():
    assert parse_music('  o   o|  ') == [4, 2]


def test_leading_and_trailing_whitespace_mixed():
    assert parse_music(' .| o ') == [1, 4]


def test_returns_list_type():
    result = parse_music('o .|')
    assert isinstance(result, list)
    assert all(isinstance(x, int) for x in result)


def test_long_repeated_pattern():
    assert parse_music('o| .| ' * 3) == [2, 1, 2, 1, 2, 1]


def test_whole_note_not_confused_with_half():
    # 'o|' must map to 2, not be split into 'o' and '|'
    assert parse_music('o| o') == [2, 4]


def test_single_space_separated_pairs():
    assert parse_music('o| .| o o| .|') == [2, 1, 4, 2, 1]


def test_ordering_preserved():
    beats = parse_music('o .| o| .| o')
    assert beats == [4, 1, 2, 1, 4]
    assert beats.index(2) == 2


def test_does_not_mutate_input():
    music = 'o o| .|'
    assert parse_music(music) == [4, 2, 1]
    assert music == 'o o| .|'
