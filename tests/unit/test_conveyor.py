
"""Automated unit tests for the virtual conveyor."""

import pytest

from sortex.conveyor import Conveyor

pytestmark = pytest.mark.unit


@pytest.fixture
def conveyor():
    """Create a fresh conveyor for each test."""
    return Conveyor()


def test_conveyor_initial_state(conveyor):
    """Verify the initial conveyor state."""
    assert conveyor.running is False
    assert conveyor.processed_count == 0


def test_conveyor_start(conveyor):
    """Verify that the conveyor starts."""
    conveyor.start()

    assert conveyor.running is True


def test_conveyor_stop(conveyor):
    """Verify that the conveyor stops."""
    conveyor.start()
    conveyor.stop()

    assert conveyor.running is False


def test_transport_when_running(conveyor):
    """Verify successful cube transportation."""
    conveyor.start()

    assert conveyor.transport() is True
    assert conveyor.processed_count == 1


def test_transport_when_stopped(conveyor):
    """Verify that a stopped conveyor cannot transport cubes."""
    assert conveyor.transport() is False
    assert conveyor.processed_count == 0


def test_multiple_cube_transport(conveyor):
    """Verify transportation of multiple cubes."""
    conveyor.start()

    for _ in range(5):
        assert conveyor.transport() is True

    assert conveyor.processed_count == 5


def test_conveyor_reset(conveyor):
    """Verify that reset restores the initial state."""
    conveyor.start()
    conveyor.transport()
    conveyor.transport()

    conveyor.reset()

    assert conveyor.running is False
    assert conveyor.processed_count == 0
