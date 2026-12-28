from solution import get_row


def test_docstring_example_1():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_empty_list():
    assert get_row([], 1) == []


def test_docstring_example_3():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_empty_rows_only():
    assert get_row([[], [], []], 5) == []


def test_value_not_present():
    assert get_row([[1, 2], [3, 4]], 9) == []


def test_single_match():
    assert get_row([[1, 2, 3]], 2) == [(0, 1)]


def test_all_values_match():
    assert get_row([[7, 7], [7]], 7) == [(0, 1), (0, 0), (1, 0)]


def test_column_descending_order_within_row():
    assert get_row([[5, 1, 5, 1, 5]], 5) == [(0, 4), (0, 2), (0, 0)]


def test_rows_ascending_order():
    lst = [[3], [3, 3], [3, 3, 3]]
    assert get_row(lst, 3) == [(0, 0), (1, 1), (1, 0), (2, 2), (2, 1), (2, 0)]


def test_negative_values():
    lst = [[-1, 0, -1], [-1, 2]]
    assert get_row(lst, -1) == [(0, 2), (0, 0), (1, 0)]


def test_zero_target():
    lst = [[0, 1], [2, 0, 0]]
    assert get_row(lst, 0) == [(0, 0), (1, 2), (1, 1)]


def test_ragged_rows_interleaved():
    lst = [
        [1, 2],
        [1, 2, 3, 2, 1],
        [],
        [2, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (3, 1)]


def test_string_values():
    lst = [["a", "b"], ["a"]]
    assert get_row(lst, "a") == [(0, 0), (1, 0)]


def test_does_not_mutate_input():
    lst = [[1, 2], [1]]
    copy = [row[:] for row in lst]
    get_row(lst, 1)
    assert lst == copy


def test_row_with_many_columns():
    row = list(range(10))
    assert get_row([row], 7) == [(0, 7)]


def test_target_only_in_last_column():
    lst = [[1, 1, 9], [2, 9]]
    assert get_row(lst, 9) == [(0, 2), (1, 1)]
