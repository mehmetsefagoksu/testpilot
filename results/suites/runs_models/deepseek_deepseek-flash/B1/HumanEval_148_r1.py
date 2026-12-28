import pytest

from solution import *


def test_docstring_examples():
    assert bf("Jupiter", "Neptune") == ("Saturn", "Uranus")
    assert bf("Earth", "Mercury") == ("Venus",)
    assert bf("Mercury", "Uranus") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_reversed_arguments_give_same_result():
    assert bf("Neptune", "Jupiter") == ("Saturn", "Uranus")
    assert bf("Mercury", "Earth") == ("Venus",)
    assert bf("Uranus", "Mercury") == ("Venus", "Earth", "Mars", "Jupiter", "Saturn")


def test_adjacent_planets_return_empty_tuple():
    names = ("Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune")
    for i in range(7):
        assert bf(names[i], names[i + 1]) == ()
        assert bf(names[i + 1], names[i]) == ()
    assert bf("Jupiter", "Saturn") == ()
    assert bf("Saturn", "Jupiter") == ()
    assert bf("Uranus", "Neptune") == ()
    assert bf("Neptune", "Uranus") == ()


def test_same_planet_returns_empty_tuple():
    for name in ("Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"):
        assert bf(name, name) == ()


def test_extremes():
    assert bf("Mercury", "Neptune") == (
        "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus"
    )
    assert bf("Neptune", "Mercury") == (
        "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus"
    )


def test_full_pairwise_table():
    names = ("Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune")
    for i in range(8):
        for j in range(8):
            if i == j:
                expected = ()
            elif i < j:
                expected = names[i + 1:j]
            else:
                expected = names[j + 1:i]
            assert bf(names[i], names[j]) == expected
            assert bf(names[j], names[i]) == expected


def test_invalid_planet_names():
    assert bf("Pluto", "Neptune") == ()
    assert bf("Mercury", "Pluto") == ()
    assert bf("Pluto", "Pluto") == ()
    assert bf("mercury", "Neptune") == ()
    assert bf("MERCURY", "NEPTUNE") == ()
    assert bf("", "Venus") == ()
    assert bf("Venus", "") == ()
    assert bf("", "") == ()
    assert bf("Sun", "Earth") == ()
    assert bf("Earth ", "Mars") == ()
    assert bf(" Mars", "Earth") == ()
    assert bf("Earth", "mars") == ()


def test_result_type_is_always_tuple():
    assert isinstance(bf("Mercury", "Mars"), tuple)
    assert isinstance(bf("Mercury", "Venus"), tuple)
    assert isinstance(bf("Mercury", "Mercury"), tuple)
    assert isinstance(bf("Foo", "Bar"), tuple)


def test_single_intermediate_planet():
    assert bf("Earth", "Jupiter") == ("Mars",)
    assert bf("Jupiter", "Earth") == ("Mars",)
    assert bf("Saturn", "Neptune") == ("Uranus",)
    assert bf("Neptune", "Saturn") == ("Uranus",)
    assert bf("Venus", "Mars") == ("Earth",)
    assert bf("Mars", "Venus") == ("Earth",)


def test_two_intermediate_planets():
    assert bf("Mercury", "Mars") == ("Venus", "Earth")
    assert bf("Mars", "Mercury") == ("Venus", "Earth")
    assert bf("Jupiter", "Uranus") == ("Saturn",)
    assert bf("Venus", "Jupiter") == ("Earth", "Mars")
