from solution import parse_music


def test_parse_music_docstring_example():
    """Test the example provided in the function docstring."""
    result = parse_music("o o| .| o| o| .| .| .| .| o o")
    assert result == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_parse_music_empty_string():
    """Test with an empty string, should return an empty list."""
    assert parse_music("") == []


def test_parse_music_single_notes():
    """Test parsing of each individual note type."""
    assert parse_music("o") == [4]
    assert parse_music("o|") == [2]
    assert parse_music(".|") == [1]


def test_parse_music_multiple_spaces():
    """Test that extra spaces (resulting in empty strings when split) are ignored."""
    assert parse_music("o   o|    .|") == [4, 2, 1]


def test_parse_music_mixed_sequence():
    """Test a custom sequence of all notes."""
    assert parse_music(".| o .| o|") == [1, 4, 1, 2]
