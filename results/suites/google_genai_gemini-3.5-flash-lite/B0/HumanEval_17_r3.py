from solution import parse_music


def test_parse_music_example():
    """Test the example provided in the docstring."""
    result = parse_music('o o| .| o| o| .| .| .| .| o o')
    assert result == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_parse_music_empty_string():
    """Test an empty string returns an empty list."""
    assert parse_music('') == []


def test_parse_music_single_notes():
    """Test parsing of each individual note type."""
    assert parse_music('o') == [4]
    assert parse_music('o|') == [2]
    assert parse_music('.|') == [1]


def test_parse_music_multiple_spaces():
    """Test that extra spaces (resulting in empty splits) are handled correctly."""
    assert parse_music('o  o|   .|') == [4, 2, 1]
    assert parse_music('   ') == []
