"""Temperature conversion utility."""


def to_celsius(value, from_unit, ndigits=None):
    """Convert a temperature value to Celsius.

    Args:
        value: The temperature to convert.
        from_unit: Source unit — 'celsius', 'fahrenheit', or 'kelvin'.
        ndigits: If given, round the result to this many decimal places.
    """
    unit = from_unit.lower()
    if unit == "celsius":
        result = float(value)
    elif unit == "fahrenheit":
        result = (value - 32) * 5 / 9
    elif unit == "kelvin":
        result = value - 273.15
    else:
        raise ValueError(f"Unknown unit: {from_unit}")
    return round(result, ndigits) if ndigits is not None else result


def to_fahrenheit(value, from_unit, ndigits=None):
    """Convert a temperature value to Fahrenheit.

    Args:
        value: The temperature to convert.
        from_unit: Source unit — 'celsius', 'fahrenheit', or 'kelvin'.
        ndigits: If given, round the result to this many decimal places.
    """
    celsius = to_celsius(value, from_unit)
    result = celsius * 9 / 5 + 32
    return round(result, ndigits) if ndigits is not None else result


def to_kelvin(value, from_unit, ndigits=None):
    """Convert a temperature value to Kelvin.

    Args:
        value: The temperature to convert.
        from_unit: Source unit — 'celsius', 'fahrenheit', or 'kelvin'.
        ndigits: If given, round the result to this many decimal places.
    """
    celsius = to_celsius(value, from_unit)
    result = celsius + 273.15
    return round(result, ndigits) if ndigits is not None else result
