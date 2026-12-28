from solution import all_prefixes


def test_empty_string():
    assert all_prefixes("") == []


def test_single_character():
    assert all_prefixes("a") == ["a"]


def test_abc():
    assert all_prefixes("abc") == ["a", "ab", "abc"]


def test_longer_string():
    assert all_prefixes("hello") == ["h", "he", "hel", "hell", "hello"]


def test_special_characters():
    assert all_prefixes("a b!") == ["a", "a ", "a b", "a b!"]
