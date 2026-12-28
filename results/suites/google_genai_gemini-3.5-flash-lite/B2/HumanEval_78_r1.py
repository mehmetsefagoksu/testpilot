from solution import hex_key

def test_empty():
    assert hex_key("") == 0

def test_example_1():
    assert hex_key("AB") == 1

def test_example_2():
    assert hex_key("1077E") == 2

def test_example_3():
    assert hex_key("ABED1A33") == 4

def test_example_4():
    assert hex_key("123456789ABCDEF0") == 6

def test_example_5():
    assert hex_key("2020") == 2

def test_all_prime_digits():
    assert hex_key("2357BD") == 6

def test_no_prime_digits():
    assert hex_key("01468ACEF") == 0
