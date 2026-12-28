from solution import *


def test_example1():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")


def test_example2():
    assert bf("Earth", "Mercury") == ("Venus",)


def test_example3():
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_adjacent_forward():
    assert bf("Mercury", "Venus") == ()


def test_adjacent_backward():
    assert bf("Venus", "Mercury") == ()


def test_adjacent_last_pair():
    assert bf("Uranus", "Neptune") == ()
    assert bf("Neptune", "Uranus") == ()


def test_same_planet():
    assert bf("Earth", "Earth") == ()
    assert bf("Mercury", "Mercury") == ()
    assert bf("Neptune", "Neptune") == ()


def test_invalid_names():
    assert bf("Pluto", "Neptune") == ()
    assert bf("Mercury", "Pluto") == ()
    assert bf("Pluto", "Nibiru") == ()
    assert bf("", "") == ()
    assert bf("mercury", "neptune") == ()
    assert bf("Mercury", "neptun") == ()


def test_reverse_order_matches_forward():
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")
    assert bf("Mercury", "Earth") == ("Venus",)
    assert bf("Uranus", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_full_range():
    assert bf("Mercury", "Neptune") == (
        "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")
    assert bf("Neptune", "Mercury") == (
        "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus")


def test_outer_extremes():
    assert bf("Mercury", "Saturn") == ("Venus", "Earth", "Mars", "Jupiter")
    assert bf("Saturn", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter")


def test_one_apart_with_gap():
    assert bf("Venus", "Mars") == ("Earth",)
    assert bf("Mars", "Venus") == ("Earth",)


def test_none_inputs():
    assert bf(None, "Earth") == ()
    assert bf("Earth", None) == ()
