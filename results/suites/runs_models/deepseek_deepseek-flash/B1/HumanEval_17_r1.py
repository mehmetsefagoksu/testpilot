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


def test_only_spaces():
    assert parse_music('   ') == []


def test_all_three_notes():
    assert parse_music('o o| .|') == [4, 2, 1]


def test_repeated_whole_notes():
    assert parse_music('o o o o') == [4, 4, 4, 4]


def test_repeated_quarter_notes():
    assert parse_music('.| .| .|') == [1, 1, 1]


def test_return_type_is_list_of_ints():
    result = parse_music('o .|')
    assert isinstance(result, list)
    assert all(isinstance(x, int) for x in result)


def test_input_not_modified_order_preserved():
    assert parse_music('.| o o| o .|') == [1, 4, 2, 4, 1]


def test_leading_and_trailing_spaces_are_ignored():
    assert parse_music(' o o| ') == [4, 2]


def test_invalid_note_raises_key_error():
    try:
        parse_music('x')
    except KeyError:
        pass
    else:
        raise AssertionError('expected KeyError for invalid note token')


def test_multiple_invalid_note_raises_key_error():
    try:
        parse_music('o x .|')
    except KeyError:
        pass
    else:
        raise AssertionError('expected KeyError for invalid note token')
