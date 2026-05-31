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
