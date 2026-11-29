
"""Automated unit tests for the virtual color sensor."""

import pytest

from sortex.sensors import ColorSensor

pytestmark = pytest.mark.unit


@pytest.fixture
def sensor():
    """Create a fresh virtual color sensor."""
    return ColorSensor()


@pytest.mark.parametrize(
    "input_color, expected",
    [
        ("RED", "RED"),
        ("BLUE", "BLUE"),
        ("red", "RED"),
        ("blue", "BLUE"),
        ("  RED  ", "RED"),
        ("GREEN", "UNKNOWN"),
        ("", "UNKNOWN"),
        (None, "UNKNOWN"),
        (123, "UNKNOWN"),
    ],
)
def test_color_detection(sensor, input_color, expected):
    """Verify supported and unsupported sensor inputs."""
    assert sensor.detect(input_color) == expected
