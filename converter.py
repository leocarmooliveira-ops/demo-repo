"""Temperature conversion utility."""


def to_celsius(value, from_unit):
    """Convert a temperature value to Celsius."""
    unit = from_unit.lower()
    if unit == "celsius":
        return float(value)
    elif unit == "fahrenheit":
        return (value - 32) * 5 / 9
    elif unit == "kelvin":
        return value - 273.15
    else:
        raise ValueError(f"Unknown unit: {from_unit}")


def to_fahrenheit(value, from_unit):
    """Convert a temperature value to Fahrenheit."""
    celsius = to_celsius(value, from_unit)
    return celsius * 9 / 5 + 32


def to_kelvin(value, from_unit):
    """Convert a temperature value to Kelvin."""
    celsius = to_celsius(value, from_unit)
    return celsius + 273.15
