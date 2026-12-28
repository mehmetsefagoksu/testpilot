from solution import exchange


def test_docstring_examples():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


def test_all_even_first_list_no_odds_needed():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_needs_one_even_available():
    assert exchange([1, 2, 4], [2, 3, 5]) == "YES"


def test_needs_one_even_none_available():
    assert exchange([1, 2, 4], [1, 3, 5]) == "NO"


def test_boundary_exactly_enough_evens():
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"


def test_boundary_one_short():
    assert exchange([1, 3, 5], [2, 4, 7]) == "NO"


def test_single_element_cases():
    assert exchange([2], [1]) == "YES"
    assert exchange([1], [2]) == "YES"
    assert exchange([1], [1]) == "NO"
    assert exchange([2], [2]) == "YES"


def test_more_evens_than_odds():
    assert exchange([1, 3], [2, 4, 6, 8]) == "YES"


def test_many_odds_few_evens():
    assert exchange([1, 3, 5, 7, 9], [2, 4]) == "NO"


def test_wrong_position_but_count_sufficient():
    # odds need not correspond to positions; only counts matter
    assert exchange([1, 1, 1, 2], [2, 4, 6]) == "YES"


def test_zero_counts_as_even():
    assert exchange([0, 1, 3], [0, 2, 5]) == "YES"
    assert exchange([1, 3], [0, 5]) == "NO"


def test_returns_string_type():
    assert isinstance(exchange([1, 2], [2, 3]), str)
    assert isinstance(exchange([1, 3], [1, 3]), str)


def test_empty_second_list():
    assert exchange([2, 4, 6], []) == "YES"
    assert exchange([1, 2, 4], []) == "NO"


def test_larger_duplicates():
    assert exchange([1, 1, 2, 2, 3, 3], [2, 2, 2, 1, 1]) == "NO"
    assert exchange([1, 1, 2, 2, 3, 3], [2, 2, 2, 2, 1]) == "YES"
