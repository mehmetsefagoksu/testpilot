from solution import all_prefixes

def test_empty_string():
    assert all_prefixes("") == []

def test_single_character():
    assert all_prefixes("a") == ["a"]

def test_multiple_characters():
    assert all_prefixes("abc") == ["a", "ab", "abc"]

def test_longer_string():
    assert all_prefixes("python") == ["p", "py", "pyt", "pyth", "pytho", "python"]

def test_special_characters_and_spaces():
    assert all_prefixes("a b c") == ["a", "a ", "a b", "a b ", "a b c"]
