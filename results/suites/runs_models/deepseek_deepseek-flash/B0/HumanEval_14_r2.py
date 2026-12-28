from solution import *

def test_all_prefixes_normal():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']

def test_all_prefixes_single_char():
    assert all_prefixes('a') == ['a']

def test_all_prefixes_empty():
    assert all_prefixes('') == []

def test_all_prefixes_longer_string():
    assert all_prefixes('hello') == ['h', 'he', 'hel', 'hell', 'hello']

def test_all_prefixes_repeated_chars():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']

def test_all_prefixes_spaces_and_symbols():
    assert all_prefixes('a b!') == ['a', 'a ', 'a b', 'a b!']

def test_all_prefixes_two_chars():
    assert all_prefixes('ab') == ['a', 'ab']

def test_all_prefixes_return_type_is_list_of_str():
    result = all_prefixes('xyz')
    assert isinstance(result, list)
    assert all(isinstance(item, str) for item in result)

def test_all_prefixes_length_matches_input():
    s = 'abcdef'
    result = all_prefixes(s)
    assert len(result) == len(s)
    assert [len(p) for p in result] == list(range(1, len(s) + 1))

def test_all_prefixes_last_prefix_is_full_string():
    s = 'prefix'
    result = all_prefixes(s)
    assert result[-1] == s

def test_all_prefixes_new_input_not_mutated_by_prefixes():
    # Prefixes are all startswith the original string's beginning
    s = 'banana'
    result = all_prefixes(s)
    for i, prefix in enumerate(result):
        assert prefix == s[:i + 1]
