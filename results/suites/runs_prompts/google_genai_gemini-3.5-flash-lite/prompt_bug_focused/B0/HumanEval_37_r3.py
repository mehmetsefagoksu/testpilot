from solution import sort_even


def test_sort_even_docstring_example_1():
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_sort_even_docstring_example_2():
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_sort_even_empty_list():
    assert sort_even([]) == []


def test_sort_even_single_element():
    assert sort_even([42]) == [42]


def test_sort_even_two_elements_unsorted():
    assert sort_even([10, 5]) == [5, 10]


def test_sort_even_two_elements_sorted():
    assert sort_even([5, 10]) == [5, 10]


def test_sort_even_three_elements():
    # evens: [3, 1] -> sorted: [1, 3]
    # odds: [2]
    # result: [1, 2, 3]
    assert sort_even([3, 2, 1]) == [1, 2, 3]


def test_sort_even_four_elements():
    # evens: [4, 2] -> sorted: [2, 4]
    # odds: [3, 1]
    # result: [2, 3, 4, 1]
    assert sort_even([4, 3, 2, 1]) == [2, 3, 4, 1]


def test_sort_even_longer_list_even_length():
    # l = [7, 0, 3, 0, 5, 0, 1, 0]
    # evens at indices 0, 2, 4, 6: [7, 3, 5, 1] -> sorted: [1, 3, 5, 7]
    # odds at indices 1, 3, 5, 7: [0, 0, 0, 0]
    assert sort_even([7, 0, 3, 0, 5, 0, 1, 0]) == [1, 0, 3, 0, 5, 0, 7, 0]


def test_sort_even_longer_list_odd_length():
    # l = [7, 0, 3, 0, 5]
    # evens at indices 0, 2, 4: [7, 3, 5] -> sorted: [3, 5, 7]
    # odds at indices 1, 3: [0, 0]
    # zip yields (3, 0), (5, 0), then extra even 7 is appended -> [3, 0, 5, 0, 7]
    assert sort_even([7, 0, 3, 0, 5]) == [3, 0, 5, 0, 7]


def test_sort_even_with_negatives_and_duplicates():
    # evens: [-1, -5, 2, -5] -> sorted: [-5, -5, -1, 2]
    # odds: [10, 20, 30]
    # len(evens) = 4, len(odds) = 3 -> appends last even (-1)
    assert sort_even([-1, 10, -5, 20, 2, 30, -5]) == [-5, 10, -5, 20, -1, 30, 2]
