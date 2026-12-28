from solution import smallest_change

def test_smallest_change_docstring_examples():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1
    assert smallest_change([1, 2, 3, 2, 1]) == 0

def test_smallest_change_empty_and_single():
    assert smallest_change([]) == 0
    assert smallest_change([42]) == 0

def test_smallest_change_even_length():
    # Length 2, already palindrome
    assert smallest_change([5, 5]) == 0
    # Length 2, needs 1 change
    assert smallest_change([5, 6]) == 1
    # Length 4, needs 2 changes
    assert smallest_change([1, 2, 3, 4]) == 2
    # Length 4, needs 1 change
    assert smallest_change([1, 2, 2, 1]) == 0
    assert smallest_change([1, 2, 9, 1]) == 1

def test_smallest_change_odd_length():
    # Length 3, already palindrome
    assert smallest_change([1, 2, 1]) == 0
    # Length 3, needs 1 change (middle element doesn't matter, but edges differ)
    assert smallest_change([1, 2, 3]) == 1
    # Length 5, mixed
    assert smallest_change([1, 2, 3, 4, 1]) == 1

def test_smallest_change_symmetry_and_indices():
    # Checks if boundary indices are correctly calculated: len(arr) - i - 1
    arr = [1, 2, 3, 4, 5, 6]
    # i=0: arr[0]=1, arr[5]=6 (differ -> +1)
    # i=1: arr[1]=2, arr[4]=5 (differ -> +1)
    # i=2: arr[2]=3, arr[3]=4 (differ -> +1)
    assert smallest_change(arr) == 3

def test_smallest_change_negatives_and_zeros():
    assert smallest_change([-1, -2, -1]) == 0
    assert smallest_change([-1, 2, 1]) == 1
    assert smallest_change([0, 0, 0, 1]) == 1
