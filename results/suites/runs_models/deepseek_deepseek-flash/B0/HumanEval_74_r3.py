from solution import *

def test_empty_lists():
    assert total_match([], []) == []

def test_first_empty_second_nonempty():
    assert total_match([], ['a']) == []

def test_first_nonempty_second_empty():
    assert total_match(['a'], []) == []

def test_docstring_example_1():
    assert total_match([], []) == []

def test_docstring_example_2():
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']

def test_docstring_example_3():
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']

def test_docstring_example_4():
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']

def test_docstring_example_5():
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']

def test_returns_first_when_equal_char_count():
    assert total_match(['ab', 'c'], ['a', 'bc']) == ['ab', 'c']

def test_equal_total_chars_but_different_lengths():
    assert total_match(['a', 'b', 'c'], ['abc']) == ['a', 'b', 'c']

def test_returns_second_when_fewer_chars():
    assert total_match(['hello', 'world'], ['hi']) == ['hi']

def test_returns_first_when_fewer_chars():
    assert total_match(['a'], ['hello', 'world']) == ['a']

def test_three_char_difference():
    assert total_match(['abc'], ['abcdef']) == ['abc']

def test_three_char_difference_reversed():
    assert total_match(['abcdef'], ['abc']) == ['abc']

def test_single_empty_strings():
    assert total_match([''], ['']) == ['']

def test_empty_string_vs_nonempty_string():
    assert total_match([''], ['a']) == ['']

def test_nonempty_string_vs_empty_string():
    assert total_match(['a'], ['']) == ['']

def test_multiple_empty_strings_tie_returns_first():
    assert total_match(['', ''], ['']) == ['', '']

def test_does_not_mutate_input_lists():
    lst1 = ['hi', 'admin']
    lst2 = ['hI', 'Hi']
    lst1_copy = list(lst1)
    lst2_copy = list(lst2)
    total_match(lst1, lst2)
    assert lst1 == lst1_copy
    assert lst2 == lst2_copy

def test_preserves_input_order_and_content():
    assert total_match(['z', 'y', 'x'], ['a', 'b', 'c', 'd']) == ['z', 'y', 'x']

def test_second_list_selected_with_many_short_strings():
    assert total_match(['aaa', 'bbb'], ['a', 'b', 'c', 'd', 'e']) == ['a', 'b', 'c', 'd', 'e']
