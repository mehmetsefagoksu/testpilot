from solution import sort_even


def test_empty():
    assert sort_even([]) == []


def test_single_element():
    assert sort_even([1]) == [1]


def test_single_element_negative():
    assert sort_even([-5]) == [-5]


def test_docstring_example_1():
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_docstring_example_2():
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_two_elements_unchanged():
    assert sort_even([9, 1]) == [9, 1]


def test_three_elements_needs_sorting():
    assert sort_even([3, 2, 1]) == [1, 2, 3]


def test_five_elements():
    assert sort_even([5, 10, 1, 20, 3]) == [1, 10, 3, 20, 5]


def test_six_elements():
    assert sort_even([9, 8, 7, 6, 5, 4]) == [5, 8, 7, 6, 9, 4]


def test_odd_indices_preserved_in_order():
    assert sort_even([1, 100, 2, 50, 3, -1]) == [1, 100, 2, 50, 3, -1]


def test_even_indices_sorted_negatives():
    assert sort_even([5, 0, -3, 0, 2, 0]) == [-3, 0, 2, 0, 5, 0]


def test_duplicates():
    assert sort_even([2, 1, 2, 3, 1]) == [1, 1, 2, 3, 2]


def test_all_equal():
    assert sort_even([4, 4, 4, 4, 4]) == [4, 4, 4, 4, 4]


def test_original_list_not_mutated():
    original = [5, 6, 3, 4]
    result = sort_even(original)
    assert result == [3, 6, 5, 4]
    assert original == [5, 6, 3, 4]


def test_result_is_new_list():
    original = [1, 2, 3]
    result = sort_even(original)
    assert result == original
    assert result is not original


def test_floats():
    assert sort_even([2.5, 0.0, -1.5, 7.0]) == [-1.5, 0.0, 2.5, 7.0]


def test_mixed_values():
    assert sort_even([10, "a", 2, "b", 7]) == [2, "a", 7, "b", 10]
