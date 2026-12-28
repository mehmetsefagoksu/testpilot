from solution import parse_music


def test_parse_music_empty():
    """Test empty string returns empty list."""
    assert parse_music("") == []


def test_parse_music_whitespace_only():
    """Test string with only whitespace returns empty list."""
    assert parse_music("   ") == []


def test_parse_music_single_whole():
    """Test parsing a single whole note."""
    assert parse_music("o") == [4]


def test_parse_music_single_half():
    """Test parsing a single half note."""
    assert parse_music("o|") == [2]


def test_parse_music_single_quarter():
    """Test parsing a single quarter note."""
    assert parse_music(".|") == [1]


def test_parse_music_docstring_example():
    """Test the example provided in the docstring."""
    result = parse_music("o o| .| o| o| .| .| .| .| o o")
    assert result == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_parse_music_multiple_spaces():
    """Test that multiple spaces between notes are handled correctly due to filtering out empty strings."""
    assert parse_music("o   o|    .|") == [4, 2, 1]


def test_parse_music_leading_and_trailing_spaces():
    """Test leading and trailing spaces."""
    assert parse_music("   o o|   ") == [4, 2]
