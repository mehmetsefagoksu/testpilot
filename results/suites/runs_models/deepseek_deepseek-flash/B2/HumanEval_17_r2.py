from solution import *


def test_docstring_example():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_single_whole_note():
    assert parse_music('o') == [4]


def test_single_half_note():
    assert parse_music('o|') == [2]


def test_single_quarter_note():
    assert parse_music('.|') == [1]


def test_empty_string():
    assert parse_music('') == []


def test_all_whole_notes():
    assert parse_music('o o o') == [4, 4, 4]


def test_all_half_notes():
    assert parse_music('o| o|') == [2, 2]


def test_all_quarter_notes():
    assert parse_music('.| .| .|') == [1, 1, 1]


def test_returns_list_of_ints():
    result = parse_music('o .| o|')
    assert isinstance(result, list)
    assert all(isinstance(x, int) for x in result)
    assert result == [4, 1, 2]


def test_leading_trailing_and_multiple_spaces():
    assert parse_music(' o  o|   .| ') == [4, 2, 1]


def test_only_spaces():
    assert parse_music('   ') == []


def test_mixed_sequence():
    assert parse_music('.| o| o .| o') == [1, 2, 4, 1, 4]


def test_repeated_notes():
    assert parse_music('o| o| o| o|') == [2, 2, 2, 2]


def test_long_sequence():
    music = ' '.join(['o', 'o|', '.|'] * 10)
    expected = [4, 2, 1] * 10
    assert parse_music(music) == expected
