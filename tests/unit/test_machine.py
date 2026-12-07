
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



def test_machine_starts_conveyor(machine):
    """Verify that starting the machine starts the conveyor."""
    machine.start()

    assert machine.conveyor.running is True


def test_machine_stops_conveyor(machine):
    """Verify that stopping the machine stops the conveyor."""
    machine.start()
    machine.stop()

    assert machine.conveyor.running is False


def test_sort_red_cube(machine):
    """Verify successful red cube sorting."""
    machine.start()

    assert machine.process_cube("RED") == "RED"
    assert machine.red_count == 1
    assert machine.blue_count == 0


def test_sort_blue_cube(machine):
    """Verify successful blue cube sorting."""
    machine.start()

    assert machine.process_cube("BLUE") == "BLUE"
    assert machine.blue_count == 1
    assert machine.red_count == 0


def test_reject_unknown_cube(machine):
    """Verify that unsupported colors are rejected."""
    machine.start()

    assert machine.process_cube("GREEN") == "REJECTED"
    assert machine.rejected_count == 1


def test_sort_when_machine_stopped(machine):
    """Verify that a stopped machine cannot process cubes."""
    assert machine.process_cube("RED") == "STOPPED"
    assert machine.red_count == 0
    assert machine.conveyor.processed_count == 0


def test_sort_when_conveyor_stopped(machine):
    """Verify fault when a running conveyor cannot transport."""

    machine.start()
    machine.conveyor.stop()

    result = machine.process_cube("RED")

    assert result == "FAULT"
    assert machine.get_status() == "FAULT"
    assert machine.red_count == 0
    assert machine.running is False

def test_multiple_cube_sorting(machine):
    """Verify sorting of multiple cube colors."""
    machine.start()

    for color in ["RED", "BLUE", "RED", "GREEN", "BLUE"]:
        machine.process_cube(color)

    assert machine.red_count == 2
    assert machine.blue_count == 2
    assert machine.rejected_count == 1
    assert machine.conveyor.processed_count == 5


def test_machine_statistics(machine):
    """Verify sorting statistics."""
    machine.start()

    machine.process_cube("RED")
    machine.process_cube("BLUE")
    machine.process_cube("GREEN")

    assert machine.get_statistics() == {
        "red": 1,
        "blue": 1,
        "rejected": 1,
        "total": 3,
    }


def test_machine_reset_after_sorting(machine):
    """Verify complete reset after processing cubes."""
    machine.start()

    machine.process_cube("RED")
    machine.process_cube("BLUE")
    machine.process_cube("GREEN")

    machine.reset()

    assert machine.running is False
    assert machine.conveyor.running is False
    assert machine.conveyor.processed_count == 0
    assert machine.get_statistics() == {
        "red": 0,
        "blue": 0,
        "rejected": 0,
        "total": 0,
    }
