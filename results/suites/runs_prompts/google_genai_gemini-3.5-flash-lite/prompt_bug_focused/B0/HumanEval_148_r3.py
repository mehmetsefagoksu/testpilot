from solution import bf

def test_example_cases():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")

def test_reverse_order():
    # planet1 comes after planet2 in the solar system
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")
    assert bf("Mercury", "Earth") == ("Venus",)

def test_adjacent_planets():
    # No planets between them
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Mercury") == ()
    assert bf("Saturn", "Uranus") == ()
    assert bf("Uranus", "Saturn") == ()

def test_same_planet():
    assert bf("Earth", "Earth") == ()
    assert bf("Mercury", "Mercury") == ()
    assert bf("Neptune", "Neptune") == ()

def test_invalid_planet_names():
    assert bf("Pluto", "Earth") == ()
    assert bf("Earth", "Pluto") == ()
    assert bf("Invalid", "AlsoInvalid") == ()
    assert bf("", "Earth") == ()
    assert bf("earth", "Mars") == ()  # Case sensitivity check

def test_edge_planets_boundaries():
    # Outer boundaries with Mercury and Neptune
    assert bf("Mercury", "Neptune") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
    assert bf("Neptune", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
    
    # Distance of 1 and 2 indices apart
    assert bf("Mercury", "Earth") == ("Venus",)
    assert bf("Mercury", "Mars") == ("Venus", "Earth")
