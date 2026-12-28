from solution import hex_key


def test_hex_key_empty_string():
    assert hex_key("") == 0


def test_hex_key_example_1():
    assert hex_key("AB") == 1


def test_hex_key_example_2():
    assert hex_key("1077E") == 2


def test_hex_key_example_3():
    assert hex_key("ABED1A33") == 4


def test_hex_key_example_4():
    assert hex_key("123456789ABCDEF0") == 6


def test_hex_key_example_5():
    assert hex_key("2020") == 2


def test_hex_key_all_primes():
    # Prime hex digits are 2, 3, 5, 7, B, D
    assert hex_key("2357BD") == 6
    assert hex_key("db7532") == 0  # lowercase letters should not match based on docstring/implementation


def test_hex_key_non_primes():
    assert hex_key("014689ACEF") == 0


def test_hex_key_mixed_case_and_repetition():
    assert hex_key("2B3D57aAbBcCdDeEfF") == 6
