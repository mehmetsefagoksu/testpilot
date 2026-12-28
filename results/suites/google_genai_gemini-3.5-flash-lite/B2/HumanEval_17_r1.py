from solution import parse_music

def test_parse_music_example():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]

def test_parse_music_empty():
    assert parse_music('') == []

def test_parse_music_extra_spaces():
    assert parse_music('o   o|    .|') == [4, 2, 1]
