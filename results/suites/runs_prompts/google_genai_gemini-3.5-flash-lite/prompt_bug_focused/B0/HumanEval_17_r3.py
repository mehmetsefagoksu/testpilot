from solution import parse_music


def test_parse_music_empty_string():
    """Test that an empty string returns an empty list."""
    assert parse_music("") == []


def test_parse_music_whitespace_only():
    """Test that strings with only whitespace return an empty list."""
    assert parse_music("   ") == []


def test_parse_music_single_whole_note():
    """Test parsing a single whole note."""
    assert parse_music("o") == [4]


def test_parse_music_single_half_note():
    """Test parsing a single half note."""
    assert parse_music("o|") == [2]


def test_parse_music_single_quarter_note():
    """Test parsing a single quarter note."""
    assert parse_music(".|") == [1]


def test_parse_music_example_from_docstring():
    """Test the exact example provided in the docstring."""
    music = "o o| .| o| o| .| .| .| .| o o"
    expected = [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]
    assert parse_music(music) == expected


def test_parse_music_multiple_spaces():
    """Test that multiple spaces between notes are handled correctly (filtered out by if x)."""
    assert parse_music("o  o|   .|") == [4, 2, 1]


def test_parse_music_leading_and_trailing_spaces():
    """Test that leading and trailing spaces do not produce extra empty elements."""
    assert parse_music("   o   o|   ") == [4, 2]
