from solution import exchange

def test_exchange_example_yes():
    # From the docstring: exchange([1, 2, 3, 4], [1, 2, 3, 4]) => "YES"
    # lst1 has 2 odds ([1, 3]), lst2 has 2 evens ([2, 4]). even (2) >= odd (2) -> "YES"
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"

def test_exchange_example_no():
    # From the docstring: exchange([1, 2, 3, 4], [1, 5, 3, 4]) => "NO"
    # lst1 has 2 odds, lst2 has 1 even ([4]). even (1) < odd (2) -> "NO"
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"

def test_exchange_lst1_already_all_even():
    # lst1 has 0 odds. Even if lst2 has no evens, even (0) >= odd (0) -> "YES"
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"

def test_exchange_exact_boundary_even_equals_odd():
    # lst1 has 3 odds ([1, 3, 5]), lst2 has 3 evens ([2, 4, 6])
    # even (3) >= odd (3) -> "YES"
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"

def test_exchange_just_below_boundary():
    # lst1 has 3 odds ([1, 3, 5]), lst2 has 2 evens ([2, 4, 1])
    # even (2) >= odd (3) is False -> "NO"
    assert exchange([1, 3, 5], [2, 4, 1]) == "NO"

def test_exchange_just_above_boundary():
    # lst1 has 2 odds ([1, 3]), lst2 has 3 evens ([2, 4, 6])
    # even (3) >= odd (2) is True -> "YES"
    assert exchange([1, 3], [2, 4, 6]) == "YES"

def test_exchange_negative_numbers():
    # Odd negative numbers count as odd, even negative numbers count as even.
    # lst1: [-1, -3] (2 odds)
    # lst2: [-2, -4] (2 evens)
    assert exchange([-1, -3], [-2, -4]) == "YES"

    # lst1: [-1] (1 odd)
    # lst2: [-3] (0 evens) -> "NO"
    assert exchange([-1], [-3]) == "NO"

def test_exchange_zero_is_even():
    # 0 is divisible by 2, so it should be counted as an even number in lst2.
    # lst1: [1] (1 odd)
    # lst2: [0] (1 even) -> even (1) >= odd (1) -> "YES"
    assert exchange([1], [0]) == "YES"

def test_exchange_single_element_lists():
    # Single element lst1 odd, lst2 even
    assert exchange([1], [2]) == "YES"
    # Single element lst1 odd, lst2 odd
    assert exchange([1], [3]) == "NO"
    # Single element lst1 even, lst2 odd
    assert exchange([2], [3]) == "YES"
