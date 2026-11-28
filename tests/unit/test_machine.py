
"""Unit tests for the core SORTEX sorting machine."""

import pytest

pytestmark = pytest.mark.unit


def test_machine_initial_status(machine):
    """Verify that a new machine is stopped."""
    assert machine.get_status() == "STOPPED"


def test_machine_default_speed(machine):
    """Verify that the default machine speed is 70 percent."""
    assert machine.speed == 70


def test_machine_initial_counters(machine):
    """Verify that production counters start at zero."""
    assert machine.red_count == 0
    assert machine.blue_count == 0


def test_machine_start(machine):
    """Verify that the machine starts successfully."""
    machine.start()

    assert machine.running is True
    assert machine.get_status() == "RUNNING"


def test_machine_stop(machine):
    """Verify that a running machine can be stopped."""
    machine.start()
    machine.stop()

    assert machine.running is False
    assert machine.get_status() == "STOPPED"


def test_machine_reset(machine):
    """Verify that reset restores the default machine state."""
    machine.start()
    machine.speed = 90
    machine.red_count = 5
    machine.blue_count = 3

    machine.reset()

    assert machine.running is False
    assert machine.speed == 70
    assert machine.red_count == 0
    assert machine.blue_count == 0
