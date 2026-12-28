from solution import all_prefixes


def test_all_prefixes_basic():
    assert all_prefixes("abc") == ["a", "ab", "abc"]


def test_all_prefixes_empty():
    assert all_prefixes("") == []


def test_all_prefixes_single_char():
    assert all_prefixes("x") == ["x"]


def test_all_prefixes_repeated_chars():
    assert all_prefixes("aaaa") == ["a", "aa", "aaa", "aaaa"]


def test_all_prefixes_special_chars():
    assert all_prefixes("a b c") == ["a", "a ", "a b", "a b ", "a b c"]
