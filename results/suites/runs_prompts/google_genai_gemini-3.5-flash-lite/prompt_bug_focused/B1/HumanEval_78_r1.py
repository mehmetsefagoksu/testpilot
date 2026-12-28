from solution import hex_key

def test_empty_string():
    assert hex_key("") == 0

def test_examples():
    assert hex_key("AB") == 1
    assert hex_key("1077E") == 2
    assert hex_key("ABED1A33") == 4
    assert hex_key("123456789ABCDEF0") == 6
    assert hex_key("2020") == 2

def test_individual_primes():
    assert hex_key("2") == 1
    assert hex_key("3") == 1
    assert hex_key("5") == 1
    assert hex_key("7") == 1
    assert hex_key("B") == 1
    assert hex_key("D") == 1

def test_individual_non_primes():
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

def test_mixed_all_primes():
    assert hex_key("2357BD") == 6
    assert hex_key("BBDD22773355") == 12

def test_mixed_no_primes():
    assert hex_key("014689ACEF") == 0
