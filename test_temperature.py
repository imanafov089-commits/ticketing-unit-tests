"""
Unit tests for celsius_to_fahrenheit function.
Online Ticketing System – Software Engineering Lab (Task 4)

Run with: pytest test_temperature.py -v
"""

import pytest
from temperature import celsius_to_fahrenheit


class TestCelsiusToFahrenheit:
    """Unit tests for the celsius_to_fahrenheit conversion function."""

    # ------------------------------------------------------------------ #
    # TC-01: Freezing point of water
    # ------------------------------------------------------------------ #
    def test_freezing_point(self):
        """0 °C should equal 32 °F (freezing point of water)."""
        assert celsius_to_fahrenheit(0) == 32.0

    # ------------------------------------------------------------------ #
    # TC-02: Boiling point of water
    # ------------------------------------------------------------------ #
    def test_boiling_point(self):
        """100 °C should equal 212 °F (boiling point of water)."""
        assert celsius_to_fahrenheit(100) == 212.0

    # ------------------------------------------------------------------ #
    # TC-03: Crossover / equal point
    # ------------------------------------------------------------------ #
    def test_crossover_point(self):
        """-40 °C equals -40 °F (the unique equal-value point of both scales)."""
        assert celsius_to_fahrenheit(-40) == -40.0

    # ------------------------------------------------------------------ #
    # TC-04: Human body temperature
    # ------------------------------------------------------------------ #
    def test_body_temperature(self):
        """37 °C should equal approximately 98.6 °F."""
        assert celsius_to_fahrenheit(37) == pytest.approx(98.6, rel=1e-3)

    # ------------------------------------------------------------------ #
    # TC-05: Absolute zero
    # ------------------------------------------------------------------ #
    def test_absolute_zero(self):
        """-273.15 °C (absolute zero) should equal approximately -459.67 °F."""
        assert celsius_to_fahrenheit(-273.15) == pytest.approx(-459.67, rel=1e-3)

    # ------------------------------------------------------------------ #
    # TC-06: Decimal / floating-point input
    # ------------------------------------------------------------------ #
    def test_decimal_input(self):
        """20.5 °C should equal approximately 68.9 °F."""
        assert celsius_to_fahrenheit(20.5) == pytest.approx(68.9, rel=1e-3)

    # ------------------------------------------------------------------ #
    # TC-07: Float zero
    # ------------------------------------------------------------------ #
    def test_float_zero(self):
        """0.0 (float) should also produce 32.0 °F."""
        assert celsius_to_fahrenheit(0.0) == 32.0

    # ------------------------------------------------------------------ #
    # TC-08: String input – must raise TypeError
    # ------------------------------------------------------------------ #
    def test_string_input_raises_type_error(self):
        """A string argument should raise TypeError."""
        with pytest.raises(TypeError):
            celsius_to_fahrenheit("hot")

    # ------------------------------------------------------------------ #
    # TC-09: None input – must raise TypeError
    # ------------------------------------------------------------------ #
    def test_none_input_raises_type_error(self):
        """None should raise TypeError because it is not numeric."""
        with pytest.raises(TypeError):
            celsius_to_fahrenheit(None)

    # ------------------------------------------------------------------ #
    # TC-10: Very large positive value
    # ------------------------------------------------------------------ #
    def test_large_value(self):
        """1,000,000 °C should equal 1,800,032 °F."""
        assert celsius_to_fahrenheit(1_000_000) == 1_800_032.0
