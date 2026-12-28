from solution import all_prefixes


def test_example():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_single_char():
    assert all_prefixes('a') == ['a']


def test_two_chars():
    assert all_prefixes('ab') == ['a', 'ab']


def test_empty_string():
    assert all_prefixes('') == []


def test_longer_string():
    assert all_prefixes('abcd') == ['a', 'ab', 'abc', 'abcd']


def test_repeated_chars():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_whitespace_and_symbols():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']
    assert all_prefixes('!@') == ['!', '!@']


def test_numeric_string():
    assert all_prefixes('123') == ['1', '12', '123']


def test_length_and_order():
    result = all_prefixes('hello')
    assert len(result) == 5
    assert result == ['h', 'he', 'hel', 'hell', 'hello']
    assert result[0] == 'h'
    assert result[-1] == 'hello'
