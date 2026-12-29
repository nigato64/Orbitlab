import pytest

from orbitlab.bodies import CelestialBody


def test_distance_3_4_5():
    a = CelestialBody("A", 1, 0, 0, 0, 0)
    b = CelestialBody("B", 1, 3, 4, 0, 0)

    assert a.distance_to(b) == pytest.approx(5.0)


def test_speed():
    body = CelestialBody("A", 1, 0, 0, 3, 4)

    assert body.speed() == pytest.approx(5.0)


def test_negative_mass_is_rejected():
    with pytest.raises(ValueError):
        CelestialBody("A", -5, 0, 0, 0, 0)

def test_zero_mass_is_rejected():
    with pytest.raises(ValueError):
        CelestialBody("B", 0, 0, 0, 0, 0)