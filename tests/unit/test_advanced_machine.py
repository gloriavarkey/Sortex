"""Advanced unit tests for the SORTEX sorting machine."""

import pytest

from sortex.machine import SortingMachine

pytestmark = pytest.mark.unit


# ==========================================================
# REUSABLE FIXTURES
# ==========================================================


@pytest.fixture
def configured_machine(machine):
    """Provide a machine with an existing production batch."""

    machine.configure_batch(3, 2)

    return machine


@pytest.fixture
def running_machine(configured_machine):
    """Provide a configured and running machine."""

    configured_machine.start()

    return configured_machine


@pytest.fixture
def paused_machine(running_machine):
    """Provide a configured and paused machine."""

    running_machine.pause()

    return running_machine


# ==========================================================
# ADVANCED INPUT VALIDATION
# ==========================================================


@pytest.mark.parametrize(
    "red_target, blue_target, expected_error",
    [
        (True, 2, TypeError),
        (2, False, TypeError),
        (2.5, 2, TypeError),
        (2, None, TypeError),
        (2, -1, ValueError),
    ],
)
def test_invalid_batch_configurations(
    configured_machine,
    red_target,
    blue_target,
    expected_error,
):
    """Reject invalid production targets without data loss."""

    with pytest.raises(expected_error):
        configured_machine.configure_batch(
            red_target,
            blue_target,
        )

    # The previous valid configuration must remain unchanged.
    assert configured_machine.batch.red_target == 3
    assert configured_machine.batch.blue_target == 2


@pytest.mark.parametrize(
    "invalid_speed",
    [True, False, 50.5, None],
)
def test_invalid_speed_preserves_previous_value(
    machine,
    invalid_speed,
):
    """Invalid speed inputs must not overwrite valid settings."""

    machine.set_speed(80)

    with pytest.raises(TypeError):
        machine.set_speed(invalid_speed)

    assert machine.speed == 80


# ==========================================================
# STATE TRANSITION TESTS
# ==========================================================


def test_pause_stopped_machine(machine):
    """Pausing a stopped machine must not change its state."""

    machine.pause()

    assert machine.get_status() == "STOPPED"
    assert machine.paused is False
    assert machine.conveyor.running is False


def test_resume_stopped_machine(machine):
    """Resuming a stopped machine must not start production."""

    machine.resume()

    assert machine.get_status() == "STOPPED"
    assert machine.running is False


def test_resume_running_machine(running_machine):
    """Resuming an already running machine preserves its state."""

    running_machine.resume()

    assert running_machine.get_status() == "RUNNING"
    assert running_machine.conveyor.running is True


def test_pause_already_paused_machine(paused_machine):
    """Repeated pause operations preserve the paused state."""

    paused_machine.pause()

    assert paused_machine.get_status() == "PAUSED"
    assert paused_machine.conveyor.running is False


def test_stop_paused_machine(paused_machine):
    """Stopping a paused machine clears the paused state."""

    paused_machine.stop()

    assert paused_machine.get_status() == "STOPPED"
    assert paused_machine.paused is False
    assert paused_machine.conveyor.running is False


def test_configure_batch_while_paused(paused_machine):
    """Prevent configuration changes during paused production."""

    with pytest.raises(RuntimeError):
        paused_machine.configure_batch(10, 10)

    assert paused_machine.batch.red_target == 3
    assert paused_machine.batch.blue_target == 2
    assert paused_machine.get_status() == "PAUSED"


# ==========================================================
# PRODUCTION DATA PRESERVATION
# ==========================================================


def test_pause_preserves_production_data(running_machine):
    """Pausing must preserve existing production counters."""

    running_machine.process_cube("RED")
    running_machine.process_cube("BLUE")

    before_pause = running_machine.get_statistics()

    running_machine.pause()

    assert running_machine.get_statistics() == before_pause
    assert running_machine.get_progress() == 40.0


def test_stop_preserves_production_data(running_machine):
    """Stopping must not delete existing production results."""

    running_machine.process_cube("RED")
    running_machine.process_cube("BLUE")

    before_stop = running_machine.get_statistics()

    running_machine.stop()

    assert running_machine.get_statistics() == before_stop
    assert running_machine.get_progress() == 40.0


def test_resume_continues_existing_batch(running_machine):
    """Resuming must continue the existing production batch."""

    running_machine.process_cube("RED")

    running_machine.pause()
    running_machine.resume()

    running_machine.process_cube("BLUE")

    assert running_machine.red_count == 1
    assert running_machine.blue_count == 1
    assert running_machine.get_progress() == 40.0


def test_invalid_batch_preserves_counters(running_machine):
    """An invalid batch must not erase existing production."""

    running_machine.process_cube("RED")
    running_machine.stop()

    with pytest.raises(ValueError):
        running_machine.configure_batch(0, 0)

    assert running_machine.red_count == 1
    assert running_machine.batch.red_target == 3
    assert running_machine.get_progress() == 20.0


def test_new_batch_clears_previous_production(running_machine):
    """A valid new batch must reset previous production data."""

    running_machine.process_cube("RED")
    running_machine.stop()

    running_machine.configure_batch(5, 5)

    assert running_machine.red_count == 0
    assert running_machine.blue_count == 0
    assert running_machine.rejected_count == 0
    assert running_machine.get_progress() == 0.0
    assert running_machine.conveyor.processed_count == 0


def test_processing_after_completion(machine):
    """Completed batches must not accept additional cubes."""

    machine.configure_batch(1, 0)
    machine.start()

    machine.process_cube("RED")

    result = machine.process_cube("BLUE")

    assert result == "COMPLETED"
    assert machine.red_count == 1
    assert machine.blue_count == 0
    assert machine.conveyor.processed_count == 1


# ==========================================================
# TEST ISOLATION
# ==========================================================


def test_machine_instance_isolation():
    """Independent machines must not share production data."""

    first_machine = SortingMachine()
    second_machine = SortingMachine()

    first_machine.configure_batch(5, 5)
    first_machine.start()
    first_machine.process_cube("RED")
    first_machine.set_speed(90)

    assert second_machine.red_count == 0
    assert second_machine.blue_count == 0
    assert second_machine.speed == 70
    assert second_machine.batch is None
    assert second_machine.get_status() == "STOPPED"

    assert first_machine.sensor is not second_machine.sensor
    assert first_machine.conveyor is not second_machine.conveyor
