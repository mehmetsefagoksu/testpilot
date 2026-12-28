from solution import all_prefixes


def test_all_prefixes_basic():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_all_prefixes_empty():
    assert all_prefixes('') == []


def test_all_prefixes_single_char():
    assert all_prefixes('x') == ['x']


def test_all_prefixes_spaces():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_all_prefixes_special_characters():
    assert all_prefixes('!@#') == ['!', '!@', '!@#']


def test_all_prefixes_unicode():
    assert all_prefixes('café') == ['c', 'ca', 'caf', 'café']
