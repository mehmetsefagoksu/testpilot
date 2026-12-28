from solution import hex_key


def test_empty_string():
    assert hex_key("") == 0


def test_single_prime_digits():
    assert hex_key("2") == 1
    assert hex_key("3") == 1
    assert hex_key("5") == 1
    assert hex_key("7") == 1
    assert hex_key("B") == 1
    assert hex_key("D") == 1


def test_single_non_prime_digits():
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


def test_docstring_examples():
    assert hex_key("AB") == 1
    assert hex_key("1077E") == 2
    assert hex_key("ABED1A33") == 4
    assert hex_key("123456789ABCDEF0") == 6
    assert hex_key("2020") == 2


def test_all_digits():
    assert hex_key("0123456789ABCDEF") == 6


def test_all_prime_digits():
    assert hex_key("2357BD") == 6


def test_no_prime_digits():
    assert hex_key("014689ACEF") == 0


def test_repeated_primes():
    assert hex_key("2222") == 4
    assert hex_key("DDDDD") == 5
    assert hex_key("BBBBBBB") == 7


def test_zeros_and_ones():
    assert hex_key("000000") == 0
    assert hex_key("111111") == 0
    assert hex_key("01010101") == 0


def test_lowercase_not_counted():
    # Docstring says symbols are always uppercase, but the behaviour is defined:
    # lowercase letters are not in the prime tuple, so they count as 0.
    assert hex_key("bd") == 0
    assert hex_key("abcd") == 0
