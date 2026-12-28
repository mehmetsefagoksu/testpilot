from solution import hex_key


def test_hex_key_empty_string():
    """Test that an empty string returns 0."""
    assert hex_key("") == 0


def test_hex_key_examples():
    """Test all examples provided in the docstring."""
    assert hex_key("AB") == 1
    assert hex_key("1077E") == 2
    assert hex_key("ABED1A33") == 4
    assert hex_key("123456789ABCDEF0") == 6
    assert hex_key("2020") == 2


def test_hex_key_all_primes():
    """Test a string consisting exclusively of prime hex digits ('2', '3', '5', '7', 'B', 'D')."""
    assert hex_key("2357BD") == 6
    assert hex_key("BB") == 2
    assert hex_key("DD") == 2


def test_hex_key_no_primes():
    """Test a string consisting of non-prime hex digits (0, 1, 4, 6, 8, 9, A, C, E, F)."""
    assert hex_key("014689ACEF") == 0


def test_hex_key_single_characters():
    """Test each valid hex digit individually to ensure correct classification."""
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

    # Primes
    assert hex_key("2") == 1
    assert hex_key("3") == 1
    assert hex_key("5") == 1
    assert hex_key("7") == 1
    assert hex_key("B") == 1
    assert hex_key("D") == 1


def test_hex_key_mixed_case_or_invalid_are_ignored():
    """Though the prompt states inputs are always correct uppercase, 
    verifying behavior on non-matching or lowercase if any. 
    (Note: implementation relies on exact membership in ('2', '3', '5', '7', 'B', 'D'))."""
    # Lowercase 'b' and 'd' are not in the tuple according to current strict implementation
    assert hex_key("b") == 0
    assert hex_key("d") == 0
