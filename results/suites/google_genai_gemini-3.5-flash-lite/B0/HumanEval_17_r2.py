from solution import parse_music


def test_parse_music_example():
    """Test the example provided in the docstring."""
    result = parse_music('o o| .| o| o| .| .| .| .| o o')
    assert result == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_parse_music_single_notes():
    """Test each valid note type individually."""
    assert parse_music('o') == [4]
    assert parse_music('o|') == [2]
    assert parse_music('.|') == [1]


def test_parse_music_mixed_notes():
    """Test a combination of various notes."""
    assert parse_music('o .| o|') == [4, 1, 2]


def test_parse_music_empty_string():
    """Test that an empty string returns an empty list."""
    assert parse_music('') == []


def test_parse_music_multiple_spaces():
    """Test handling of multiple spaces between notes (handled by empty string filtering)."""
    assert parse_music('o  o|   .|') == [4, 2, 1]
