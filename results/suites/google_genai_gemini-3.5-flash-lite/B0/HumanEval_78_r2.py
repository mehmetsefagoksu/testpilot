from solution import hex_key


def test_hex_key_empty():
    """Test with an empty string."""
    assert hex_key("") == 0


def test_hex_key_examples():
    """Test with all examples provided in the docstring."""
    assert hex_key("AB") == 1
    assert hex_key("1077E") == 2
    assert hex_key("ABED1A33") == 4
    assert hex_key("123456789ABCDEF0") == 6
    assert hex_key("2020") == 2


def test_hex_key_all_primes():
    """Test a string containing only prime hexadecimal digits."""
    # 2, 3, 5, 7, B, D are primes
    assert hex_key("2357BD") == 6
    assert hex_key("BBDD775322") == 10


def test_hex_key_no_primes():
    """Test a string containing only non-prime hexadecimal digits."""
    # 0, 1, 4, 6, 8, 9, A, C, E, F are not primes
    assert hex_key("014689ACEF") == 0


def test_hex_key_single_digits():
    """Test all individual valid hexadecimal characters."""
    digits = "0123456789ABCDEF"
    expected_results = {
        '0': 0, '1': 0, '2': 1, '3': 1,
        '4': 0, '5': 1, '6': 0, '7': 1,
        '8': 0, '9': 0, 'A': 0, 'B': 1,
        'C': 0, 'D': 1, 'E': 0, 'F': 0
    }
    for char, expected in expected_results.items():
        assert hex_key(char) == expected
