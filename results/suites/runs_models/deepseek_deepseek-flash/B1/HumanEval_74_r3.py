from solution import total_match


def test_both_empty():
    assert total_match([], []) == []


def test_empty_first_non_empty_second():
    assert total_match([], ['a']) == []


def test_empty_second_non_empty_first():
    assert total_match(['a'], []) == []


def test_both_empty_lists_of_lists_identity():
    lst1 = []
    lst2 = []
    assert total_match(lst1, lst2) is lst1


def test_docstring_example_2():
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_docstring_example_3():
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_docstring_example_4():
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_docstring_example_5():
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_tie_returns_first_list():
    lst1 = ['abc', 'de']
    lst2 = ['xy', 'zwv']
    assert total_match(lst1, lst2) is lst1


def test_tie_with_same_elements_returns_first_identity():
    lst1 = ['ab', 'cd']
    lst2 = ['ab', 'cd']
    assert total_match(lst1, lst2) is lst1


def test_returns_first_object_when_first_shorter():
    lst1 = ['a']
    lst2 = ['bc']
    assert total_match(lst1, lst2) is lst1


def test_returns_second_object_when_second_shorter():
    lst1 = ['bc']
    lst2 = ['a']
    assert total_match(lst1, lst2) is lst2


def test_empty_strings_do_not_contribute():
    assert total_match(['', ''], ['']) is not None
    lst1 = ['', '']
    lst2 = ['']
    assert total_match(lst1, lst2) is lst1


def test_empty_strings_second_shorter():
    lst1 = ['a']
    lst2 = ['', '', '']
    assert total_match(lst1, lst2) is lst2


def test_difference_of_one_char():
    lst1 = ['abc']  # 3
    lst2 = ['abcd']  # 4
    assert total_match(lst1, lst2) is lst1
    assert total_match(lst2, lst1) is lst1


def test_many_short_strings_vs_few_long():
    lst1 = ['a', 'b', 'c']  # 3
    lst2 = ['xxxx']  # 4
    assert total_match(lst1, lst2) is lst1


def test_many_short_strings_vs_few_long_swapped():
    lst1 = ['xxxx']  # 4
    lst2 = ['a', 'b', 'c']  # 3
    assert total_match(lst1, lst2) is lst2


def test_single_element_equal_length_tie():
    lst1 = ['abc']
    lst2 = ['xyz']
    assert total_match(lst1, lst2) is lst1


def test_long_strings():
    lst1 = ['a' * 100]
    lst2 = ['a' * 99, 'b']
    assert total_match(lst1, lst2) is lst1
    lst3 = ['a' * 101]
    lst4 = ['a' * 99, 'b']
    assert total_match(lst3, lst4) is lst4


def test_result_contents_exact():
    result = total_match(['hi', 'admin'], ['hI', 'Hi'])
    assert result == ['hI', 'Hi']
    assert len(result) == 2
