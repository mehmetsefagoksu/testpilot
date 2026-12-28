from solution import *


def test_forward_pair():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")


def test_backward_pair():
    assert bf("Earth", "Mercury") == ("Venus",)


def test_wide_span():
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_reversed_wide_span():
    assert bf("Uranus", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_adjacent_planets_give_empty_tuple():
    assert bf("Mercury", "Venus") == ()
    assert bf("Venus", "Mercury") == ()
    assert bf("Saturn", "Jupiter") == ()


def test_two_apart():
    assert bf("Mercury", "Earth") == ("Venus",)
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Venus", "Mars") == ("Earth",)
    assert bf("Neptune", "Saturn") == ("Uranus",)


def test_ends_of_solar_system():
    assert bf("Mercury", "Neptune") == (
        "Venus",
        "Earth",
        "Mars",
        "Jupiter",
        "Saturn",
        "Uranus",
    )
    assert bf("Neptune", "Mercury") == (
        "Venus",
        "Earth",
        "Mars",
        "Jupiter",
        "Saturn",
        "Uranus",
    )


def test_same_planet_returns_empty():
    assert bf("Mercury", "Mercury") == ()
    assert bf("Earth", "Earth") == ()
    assert bf("Neptune", "Neptune") == ()


def test_invalid_names_return_empty():
    assert bf("Pluto", "Neptune") == ()
    assert bf("Mercury", "Pluto") == ()
    assert bf("Pluto", "Pluto") == ()
    assert bf("mercury", "venus") == ()
    assert bf("", "") == ()
    assert bf("Mercury", "") == ()


def test_result_is_a_tuple():
    assert isinstance(bf("Mars", "Jupiter"), tuple)
    assert isinstance(bf("Jupiter", "Neptune"), tuple)


def test_all_pairs_between_inner_and_outer():
    assert bf("Mars", "Neptune") == ("Jupiter", "Saturn", "Uranus")
    assert bf("Neptune", "Mars") == ("Jupiter", "Saturn", "Uranus")
    assert bf("Venus", "Saturn") == ("Earth", "Mars", "Jupiter")
    assert bf("Saturn", "Venus") == ("Earth", "Mars", "Jupiter")
