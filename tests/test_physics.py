import pytest

from orbitlab.bodies import CelestialBody
from orbitlab.physics import gravitational_force, gravitational_acceleration, gravitational_force_vector


def test_reference():
    a = CelestialBody("A", 1000, 0, 0, 0, 0)
    b = CelestialBody("B", 1000, 3, 4, 0, 0)

    assert gravitational_force(a,b) == pytest.approx(2.66972e-06)


def test_double():
    a = CelestialBody("A", 1000, 0, 0, 0, 0)
    b = CelestialBody("B", 1000, 2, 3, 0, 0)
    c = CelestialBody("C", 1000, 4, 6, 0, 0)

    assert gravitational_force(a,c) == pytest.approx(gravitational_force(a,b)/4)


def test_action_reaction():
    # crée a et b comme dans test_reference
    a = CelestialBody("A", 1000, 0, 0, 0, 0)
    b = CelestialBody("B", 1000, 3, 4, 0, 0)

    fx_a, fy_a = gravitational_force_vector(a, b)
    fx_b, fy_b = gravitational_force_vector(b, a)

    assert fx_a == pytest.approx(-fx_b)
    assert fy_a == pytest.approx(-fy_b)

def test_same_position_is_rejected():
    a = CelestialBody("A", 1000, 2, 3, 0, 0)
    b = CelestialBody("B", 1000, 2, 3, 0, 0)

    with pytest.raises(ValueError):
        gravitational_force(a, b)

def test_acceleration_uses_body_mass():
    a = CelestialBody("A", 1000, 0, 0, 0, 0)
    b = CelestialBody("B", 2000, 3, 4, 0, 0)

    ax, ay = gravitational_acceleration(a, b)

    assert ax == pytest.approx(3.203664e-09, rel=1e-6, abs=0)
    assert ay == pytest.approx(4.271552e-09, rel=1e-6, abs=0)
