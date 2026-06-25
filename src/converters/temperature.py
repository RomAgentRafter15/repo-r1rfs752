"""Temperature conversion utilities."""


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def celsius_to_kelvin(celsius):
    """Convert Celsius to Kelvin.

    Raises:
        ValueError: If resulting temperature is below absolute zero.
    """
    kelvin = celsius + 273.15
    if kelvin < 0:
        raise ValueError("Temperature cannot be below absolute zero")
    return kelvin


def kelvin_to_celsius(kelvin):
    """Convert Kelvin to Celsius.

    Raises:
        ValueError: If kelvin is negative.
    """
    if kelvin < 0:
        raise ValueError("Kelvin cannot be negative")
    return kelvin - 273.15
