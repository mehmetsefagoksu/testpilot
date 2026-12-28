from solution import hex_key


def test_hex_key_empty():
    """Test that an empty string returns 0."""
    assert hex_key("") == 0


def test_hex_key_examples():
    """Test the examples provided in the docstring."""
    assert hex_key("AB") == 1
    assert hex_key("1077E") == 2
    assert hex_key("ABED1A33") == 4
    assert hex_key("123456789ABCDEF0") == 6
    assert hex_key("2020") == 2


def test_hex_key_all_primes():
    """Test a string containing only prime hexadecimal digits."""
    # Primes: 2, 3, 5, 7, B, D
    assert hex_key("2357BD") == 6


def test_hex_key_no_primes():
    """Test a string containing no prime hexadecimal digits."""
    # Non-primes: 0, 1, 4, 6, 8, 9, A, C, E, F
    assert hex_key("014689ACEF") == 0


def test_hex_key_lowercase_letters_ignored():
    """Test that lowercase letters (if any were passed, though assumed uppercase)
    are treated strictly based on the uppercase prime list ('B', 'D')."""
    # 'b' and 'd' are lowercase, whereas the implementation checks uppercase 'B' and 'D'.
    # This verifies the current implementation behavior on lowercase inputs.
    assert hex_key("bd") == 0
    assert hex_key("BD") == 2


def test_hex_key_single_characters():
    """Test all possible valid hex characters individually to ensure
    primes and non-primes are correctly categorized."""
    # Primes
    assert hex_key("2") == 1
    assert hex_key("3") == 1
    assert hex_key("5") == 1
    assert hex_key("7") == 1
    assert hex_key("B") == 1
    assert hex_key("D") == 1

    # Non-primes
    assert hex_key("0") == 0
    assert hex_key("1") == 0
    assert hex_key("4") == 0
    assert hex_key("6") == 0
    assert hex_key("8") == 0
    assert hex_key("9") == 0
    assert hex_key("A") == 0
    assert hex_key("C") == 0
    assert hex_key("E") == 0
    assert hex_key("F") == 0
