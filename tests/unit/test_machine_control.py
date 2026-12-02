"""Unit tests for production batch and machine control."""

import pytest

pytestmark = pytest.mark.unit


def test_configure_batch(machine):
    """Verify production batch configuration."""

    machine.configure_batch(60, 40)

    assert machine.batch.red_target == 60
    assert machine.batch.blue_target == 40
    assert machine.batch.total_target == 100


def test_configure_batch_while_running(machine):
    """Prevent configuration changes during production."""

    machine.start()

    with pytest.raises(RuntimeError):
        machine.configure_batch(60, 40)


@pytest.mark.parametrize("speed", [0, 50, 100])
def test_valid_speed(machine, speed):
    """Verify valid machine speed values."""

    machine.set_speed(speed)

    assert machine.speed == speed


@pytest.mark.parametrize("speed", [-1, 101])
def test_invalid_speed(machine, speed):
    """Verify that invalid speed values are rejected."""

    with pytest.raises(ValueError):
        machine.set_speed(speed)


def test_invalid_speed_type(machine):
    """Verify that non-integer speed values are rejected."""

    with pytest.raises(TypeError):
        machine.set_speed("fast")


def test_pause_machine(machine):
    """Verify that pausing stops the conveyor."""

    machine.start()
    machine.pause()

    assert machine.running is False
    assert machine.paused is True
    assert machine.conveyor.running is False
    assert machine.get_status() == "PAUSED"


def test_resume_machine(machine):
    """Verify that a paused machine can resume."""

    machine.start()
    machine.pause()
    machine.resume()

    assert machine.running is True
    assert machine.paused is False
    assert machine.conveyor.running is True
    assert machine.get_status() == "RUNNING"


def test_sort_while_paused(machine):
    """Prevent cube sorting while the machine is paused."""

    machine.start()
    machine.pause()

    result = machine.process_cube("RED")

    assert result == "PAUSED"
    assert machine.red_count == 0


def test_automatic_batch_completion(machine):
    """Verify automatic stopping after target completion."""

    machine.configure_batch(1, 1)
    machine.start()

    machine.process_cube("RED")
    machine.process_cube("BLUE")

    assert machine.get_status() == "COMPLETED"
    assert machine.running is False
    assert machine.conveyor.running is False
    assert machine.get_progress() == 100.0


def test_reject_excess_red_cube(machine):
    """Prevent production beyond the red target."""

    machine.configure_batch(1, 2)
    machine.start()

    machine.process_cube("RED")
    result = machine.process_cube("RED")

    assert result == "REJECTED"
    assert machine.red_count == 1
    assert machine.rejected_count == 1


def test_reject_excess_blue_cube(machine):
    """Prevent production beyond the blue target."""

    machine.configure_batch(2, 1)
    machine.start()

    machine.process_cube("BLUE")
    result = machine.process_cube("BLUE")

    assert result == "REJECTED"
    assert machine.blue_count == 1
    assert machine.rejected_count == 1


def test_production_progress(machine):
    """Verify production progress calculation."""

    machine.configure_batch(2, 2)
    machine.start()

    machine.process_cube("RED")
    machine.process_cube("BLUE")

    assert machine.get_progress() == 50.0


def test_reset_completed_batch(machine):
    """Verify reset after successful batch completion."""

    machine.configure_batch(1, 0)
    machine.start()

    machine.process_cube("RED")
    machine.reset()

    assert machine.batch is None
    assert machine.completed is False
    assert machine.get_status() == "STOPPED"
    assert machine.get_progress() == 0.0
    assert machine.red_count == 0
    assert machine.speed == 70


def test_restart_completed_batch(machine):
    """Prevent restarting an already completed batch."""

    machine.configure_batch(1, 0)
    machine.start()
    machine.process_cube("RED")

    machine.start()

    assert machine.get_status() == "COMPLETED"
    assert machine.running is False
    assert machine.conveyor.running is False
