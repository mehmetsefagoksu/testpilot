from solution import *


def test_docstring_example():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_empty_string():
    assert parse_music('') == []


def test_whitespace_only():
    assert parse_music(' ') == []
    assert parse_music('   ') == []


def test_single_whole_note():
    assert parse_music('o') == [4]


def test_single_half_note():
    assert parse_music('o|') == [2]


def test_single_quarter_note():
    assert parse_music('.|') == [1]


def test_repeated_same_note():
    assert parse_music('o o o o') == [4, 4, 4, 4]
    assert parse_music('o| o| o|') == [2, 2, 2]
    assert parse_music('.| .| .| .| .|') == [1, 1, 1, 1, 1]


def test_extra_spaces_are_ignored():
    assert parse_music('o  o|   .|') == [4, 2, 1]
    assert parse_music('  o o| .|  ') == [4, 2, 1]


def test_all_three_notes_in_order():
    assert parse_music('o| .| o') == [2, 1, 4]


def test_long_sequence():
    s = '.| ' * 10 + 'o| ' * 5 + 'o ' * 3
    expected = [1] * 10 + [2] * 5 + [4] * 3
    assert parse_music(s) == expected


def test_result_is_list_of_ints():
    result = parse_music('o o| .|')
    assert isinstance(result, list)
    assert all(isinstance(x, int) for x in result)


def test_result_is_flat_list():
    assert parse_music('o|') == [2]
    assert len(parse_music('o| o|')) == 2
