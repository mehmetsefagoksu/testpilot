from solution import hex_key


def test_empty_string():
    assert hex_key("") == 0


def test_no_primes():
    # 0, 1, 4, 6, 8, 9, A, C, E, F are not in ('2', '3', '5', '7', 'B', 'D')
    assert hex_key("014689ACEF") == 0


def test_all_primes():
    # Each character is a prime hex digit: 2, 3, 5, 7, B, D
    assert hex_key("2357BD") == 6
    assert hex_key("BBDD7532") == 8


def test_provided_examples():
    assert hex_key("AB") == 1
    assert hex_key("1077E") == 2
    assert hex_key("ABED1A33") == 4
    assert hex_key("123456789ABCDEF0") == 6
    assert hex_key("2020") == 2


def test_individual_prime_digits():
    assert hex_key("2") == 1
    assert hex_key("3") == 1
    assert hex_key("5") == 1
    assert hex_key("7") == 1
    assert hex_key("B") == 1
    assert hex_key("D") == 1


def test_individual_non_prime_digits():
    for char in "014689ACEF":
        assert hex_key(char) == 0


def test_mixed_case_and_repetition():
    assert hex_key("22335577BBDD") == 12
    assert hex_key("7B7B") == 4
