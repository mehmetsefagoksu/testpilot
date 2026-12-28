from solution import *

def test_add_example():
    assert add([4, 2, 6, 7]) == 2

def test_add_various():
    # Odd indices are 1, 3, 5...
    # [odd_index_0(idx 0), even_index_1(idx 1), odd_index_2(idx 2), even_index_3(idx 3)]
    # Let's test single element list (no odd indices)
    assert add([4]) == 0
    # List with length 2: index 1 is even number
    assert add([1, 4]) == 4
    # List with length 2: index 1 is odd number
    assert add([1, 3]) == 0
    # Multiple elements, mixed
    assert add([1, 2, 3, 4]) == 6  # index 1 is 2 (even), index 3 is 4 (even) -> 2 + 4 = 6
    assert add([1, 3, 3, 4]) == 4  # index 1 is 3 (odd), index 3 is 4 (even) -> 4
    assert add([1, 2, 3, 5]) == 2  # index 1 is 2 (even), index 3 is 5 (odd) -> 2
    # Negative numbers
    assert add([1, -2, 3, -4]) == -6 # index 1 is -2 (even), index 3 is -4 (even) -> -6
