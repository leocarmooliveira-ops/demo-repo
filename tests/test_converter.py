"""Tests for the temperature converter."""
import pytest
from converter import to_celsius, to_fahrenheit, to_kelvin


def test_celsius_to_fahrenheit():
    assert to_fahrenheit(0, "celsius") == 32.0
    assert to_fahrenheit(100, "celsius") == 212.0


def test_fahrenheit_to_celsius():
    assert to_celsius(32, "fahrenheit") == 0.0
    assert to_celsius(212, "fahrenheit") == 100.0


def test_celsius_to_kelvin():
    assert to_kelvin(0, "celsius") == 273.15


def test_kelvin_to_celsius():
    assert to_celsius(273.15, "kelvin") == 0.0


def test_unknown_unit_raises():
    with pytest.raises(ValueError):
        to_celsius(100, "rankine")


def test_ndigits_rounding():
    # Body temperature: 98.6 F -> 37.0 C (not 36.99999999...)
    assert to_celsius(98.6, "fahrenheit", ndigits=2) == 37.0
    assert to_fahrenheit(37, "celsius", ndigits=1) == 98.6
    assert to_kelvin(0, "celsius", ndigits=1) == 273.2
