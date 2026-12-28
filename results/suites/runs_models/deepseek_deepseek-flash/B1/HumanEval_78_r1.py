from solution import hex_key


def test_example_ab():
    assert hex_key("AB") == 1


def test_example_1077e():
    assert hex_key("1077E") == 2


def test_example_abed1a33():
    assert hex_key("ABED1A33") == 4


def test_example_all_digits():
    assert hex_key("123456789ABCDEF0") == 6


def test_example_2020():
    assert hex_key("2020") == 2


def test_empty_string():
    assert hex_key("") == 0


def test_single_prime_digits():
    for ch in "2357BD":
        assert hex_key(ch) == 1


def test_single_non_prime_digits():
    for ch in "014689ACEF":
        assert hex_key(ch) == 0


def test_all_prime_digits():
    assert hex_key("2357BD") == 6


def test_all_non_prime_digits():
    assert hex_key("014689ACEF") == 0


def test_repeated_digits():
    assert hex_key("222222") == 6
    assert hex_key("BBBB") == 4
    assert hex_key("DDDD") == 4
    assert hex_key("1111") == 0


def test_mixed_case_insensitivity_not_applied():
    # lowercase letters are not prime digits per the spec
    assert hex_key("bd") == 0


def test_zero_string():
    assert hex_key("0") == 0


def test_long_string():
    s = "0123456789ABCDEF" * 2
    assert hex_key(s) == 12
