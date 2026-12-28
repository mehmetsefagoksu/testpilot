from solution import bf

def test_jupiter_neptune():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")

def test_earth_mercury():
    assert bf("Earth", "Mercury") == ("Venus",)

def test_mercury_uranus():
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_reverse_order():
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")

def test_adjacent_planets():
    assert bf("Mercury", "Venus") == ()

def test_same_planet():
    assert bf("Earth", "Earth") == ()

def test_invalid_planet1():
    assert bf("Pluto", "Earth") == ()

def test_invalid_planet2():
    assert bf("Earth", "Pluto") == ()

def test_both_invalid():
    assert bf("Foo", "Bar") == ()

def test_case_sensitivity():
    assert bf("earth", "Mercury") == ()
