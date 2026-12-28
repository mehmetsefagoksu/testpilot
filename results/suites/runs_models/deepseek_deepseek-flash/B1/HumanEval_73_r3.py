from solution import smallest_change


def test_example_1():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_example_2():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_example_3():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_empty():
    assert smallest_change([]) == 0


def test_single_element():
    assert smallest_change([5]) == 0


def test_two_equal():
    assert smallest_change([3, 3]) == 0


def test_two_different():
    assert smallest_change([1, 2]) == 1


def test_all_same():
    assert smallest_change([7, 7, 7, 7, 7, 7]) == 0


def test_three_different_ends():
    assert smallest_change([1, 2, 2]) == 1


def test_three_same_ends():
    assert smallest_change([1, 9, 1]) == 0


def test_length_four_all_different():
    assert smallest_change([1, 2, 3, 4]) == 2


def test_length_four_partial():
    assert smallest_change([1, 2, 3, 1]) == 1


def test_negatives():
    assert smallest_change([-1, 2, 2, -1]) == 0


def test_negatives_diff():
    assert smallest_change([-1, 2, 3, -2]) == 2


def test_zeros():
    assert smallest_change([0, 0, 0]) == 0


def test_zeros_and_others():
    assert smallest_change([0, 1, 0, 0]) == 1


def test_middle_element_irrelevant_odd_length():
    assert smallest_change([1, 2, 3, 4, 5, 1]) == 2


def test_odd_length_only_ends_compared():
    # pairs: (1,5), (2,4), middle 3 ignored -> 2 mismatches
    assert smallest_change([1, 2, 3, 4, 5]) == 2


def test_large_palindrome():
    arr = list(range(50)) + list(range(49, -1, -1))
    assert smallest_change(arr) == 0


def test_large_anti_palindrome():
    arr = list(range(20))
    assert smallest_change(arr) == 10


def test_repeated_pairs():
    # pairs: (1,2) mismatch, (1,2) mismatch -> 2
    assert smallest_change([1, 1, 2, 2]) == 2


def test_tuple_input():
    assert smallest_change((1, 2, 3, 1)) == 1


def test_string_input():
    assert smallest_change("abcba") == 0
    assert smallest_change("abcdef") == 3
