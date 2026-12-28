from solution import hex_key

def test_empty_string():
    assert hex_key("") == 0

def test_example_ab():
    assert hex_key("AB") == 1

def test_example_1077e():
    assert hex_key("1077E") == 2

def test_example_abed1a33():
    assert hex_key("ABED1A33") == 4

def test_example_full_hex():
    assert hex_key("123456789ABCDEF0") == 6

def test_example_2020():
    assert hex_key("2020") == 2

def test_all_primes():
    assert hex_key("2357BD") == 6

def test_no_primes():
    assert hex_key("014689ACEF") == 0
