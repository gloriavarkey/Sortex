"""Hardware fault handling and recovery tests for SORTEX."""

import logging
from unittest.mock import patch

import pytest

pytestmark = pytest.mark.unit


# ==========================================================
# REUSABLE FIXTURE
# ==========================================================


@pytest.fixture
def faulted_machine(machine):
    """Provide a machine with an active simulated sensor fault."""

    machine.start()

    with patch.object(
        machine.sensor,
        "detect",
        side_effect=ConnectionError("Sensor disconnected"),
    ):
        machine.process_cube("RED")

    return machine


# ==========================================================
# INITIAL FAULT STATE
# ==========================================================


def test_initial_fault_information(machine):
    """Verify that a new machine has no active faults."""

    assert machine.get_fault_info() == {
        "faulted": False,
        "last_error": None,
        "fault_count": 0,
    }


def test_fault_state(faulted_machine):
    """Verify machine state after a hardware failure."""

    assert faulted_machine.get_status() == "FAULT"
    assert faulted_machine.faulted is True
    assert faulted_machine.running is False
    assert faulted_machine.paused is False
    assert faulted_machine.conveyor.running is False


def test_fault_information(faulted_machine):
    """Verify stored hardware fault information."""

    information = faulted_machine.get_fault_info()

    assert information["faulted"] is True
    assert information["fault_count"] == 1
    assert "Sensor disconnected" in information["last_error"]


# ==========================================================
# MACHINE CONTROL DURING FAULTS
# ==========================================================


@pytest.mark.parametrize(
    "operation",
    ["start", "resume", "pause", "stop"],
)
def test_control_operations_during_fault(
    faulted_machine,
    operation,
):
    """Normal control operations must not clear an active fault."""

    getattr(faulted_machine, operation)()

    assert faulted_machine.get_status() == "FAULT"
    assert faulted_machine.running is False


def test_no_processing_during_fault(faulted_machine):
    """Prevent additional hardware access while faulted."""

    with (
        patch.object(
            faulted_machine.sensor,
            "detect",
        ) as sensor_mock,
        patch.object(
            faulted_machine.conveyor,
            "transport",
        ) as conveyor_mock,
    ):
        result = faulted_machine.process_cube("BLUE")

    assert result == "FAULT"

    sensor_mock.assert_not_called()
    conveyor_mock.assert_not_called()


def test_configure_batch_during_fault(faulted_machine):
    """Prevent batch configuration during an active fault."""

    with pytest.raises(RuntimeError, match="Recover"):
        faulted_machine.configure_batch(5, 5)

    assert faulted_machine.get_status() == "FAULT"


# ==========================================================
# RECOVERY TESTS
# ==========================================================


def test_successful_fault_recovery(faulted_machine):
    """Recover without automatically starting production."""

    assert faulted_machine.recover() is True

    assert faulted_machine.get_status() == "STOPPED"
    assert faulted_machine.faulted is False
    assert faulted_machine.last_error is None
    assert faulted_machine.running is False
    assert faulted_machine.conveyor.running is False
    assert faulted_machine.fault_count == 1


def test_recover_without_fault(machine):
    """Recovery is unnecessary when no fault exists."""

    assert machine.recover() is False
    assert machine.get_status() == "STOPPED"


def test_repeated_recovery(faulted_machine):
    """A recovered machine cannot recover a second time."""

    assert faulted_machine.recover() is True
    assert faulted_machine.recover() is False


def test_restart_after_recovery(faulted_machine):
    """Verify that explicit restart enables production."""

    faulted_machine.recover()
    faulted_machine.start()

    assert faulted_machine.get_status() == "RUNNING"
    assert faulted_machine.process_cube("BLUE") == "BLUE"
    assert faulted_machine.blue_count == 1


def test_failed_recovery(faulted_machine):
    """Keep the machine faulted when recovery fails."""

    with patch.object(
        faulted_machine.conveyor,
        "stop",
        side_effect=RuntimeError("Motor unavailable"),
    ):
        result = faulted_machine.recover()

    assert result is False
    assert faulted_machine.get_status() == "FAULT"
    assert "Recovery failed" in faulted_machine.last_error


# ==========================================================
# PRODUCTION DATA PRESERVATION
# ==========================================================


def test_fault_preserves_production_counters(machine):
    """A hardware fault must not erase completed production."""

    machine.start()

    machine.process_cube("RED")
    machine.process_cube("BLUE")
    machine.process_cube("GREEN")

    previous_statistics = machine.get_statistics()

    with patch.object(
        machine.sensor,
        "detect",
        side_effect=TimeoutError("Sensor timeout"),
    ):
        assert machine.process_cube("RED") == "FAULT"

    assert machine.get_statistics() == previous_statistics


def test_recovery_preserves_batch(machine):
    """Recovery must preserve the configured batch and progress."""

    machine.configure_batch(3, 2)
    machine.start()

    machine.process_cube("RED")
    machine.process_cube("BLUE")

    with patch.object(
        machine.conveyor,
        "transport",
        return_value=False,
    ):
        machine.process_cube("RED")

    assert machine.recover() is True

    assert machine.batch.red_target == 3
    assert machine.batch.blue_target == 2

    assert machine.red_count == 1
    assert machine.blue_count == 1

    assert machine.get_progress() == 40.0


def test_complete_batch_after_recovery(machine):
    """Continue an interrupted batch until completion."""

    machine.configure_batch(2, 1)
    machine.start()

    machine.process_cube("RED")

    with patch.object(
        machine.sensor,
        "detect",
        side_effect=ConnectionError("Sensor failure"),
    ):
        machine.process_cube("BLUE")

    machine.recover()
    machine.start()

    machine.process_cube("BLUE")
    machine.process_cube("RED")

    assert machine.get_status() == "COMPLETED"
    assert machine.get_progress() == 100.0


def test_multiple_fault_events(machine):
    """Verify that multiple hardware faults are recorded."""

    for _ in range(2):

        machine.start()

        with patch.object(
            machine.conveyor,
            "transport",
            return_value=False,
        ):
            assert machine.process_cube("RED") == "FAULT"

        assert machine.recover() is True

    assert machine.fault_count == 2


# ==========================================================
# HARDWARE CONTROL FAILURES
# ==========================================================


def test_conveyor_startup_failure(machine):
    """Handle a simulated conveyor startup exception."""

    with patch.object(
        machine.conveyor,
        "start",
        side_effect=RuntimeError("Startup failed"),
    ):
        machine.start()

    assert machine.get_status() == "FAULT"
    assert "startup failure" in machine.last_error


def test_conveyor_shutdown_failure(machine):
    """Record a failure during conveyor shutdown."""

    machine.start()

    with patch.object(
        machine.conveyor,
        "stop",
        side_effect=RuntimeError("Shutdown failed"),
    ):
        machine.stop()

    assert machine.get_status() == "FAULT"
    assert "conveyor stop failed" in machine.last_error
    assert machine.running is False


def test_conveyor_pause_failure(machine):
    """Handle a failure while pausing production."""

    machine.start()

    with patch.object(
        machine.conveyor,
        "stop",
        side_effect=RuntimeError("Pause failed"),
    ):
        machine.pause()

    assert machine.get_status() == "FAULT"
    assert machine.paused is False


def test_fault_during_batch_completion(machine):
    """Handle conveyor shutdown failure at batch completion."""

    machine.configure_batch(1, 0)
    machine.start()

    with patch.object(
        machine.conveyor,
        "stop",
        side_effect=RuntimeError("Stop failed"),
    ):
        result = machine.process_cube("RED")

    assert result == "FAULT"
    assert machine.get_status() == "FAULT"
    assert machine.red_count == 1
    assert machine.get_progress() == 100.0


# ==========================================================
# RESET AND LOGGING
# ==========================================================


def test_reset_clears_fault_information(faulted_machine):
    """A successful full reset clears fault information."""

    faulted_machine.reset()

    assert faulted_machine.get_status() == "STOPPED"

    assert faulted_machine.get_fault_info() == {
        "faulted": False,
        "last_error": None,
        "fault_count": 0,
    }


def test_reset_failure(machine):
    """Preserve fault state when conveyor reset fails."""

    with patch.object(
        machine.conveyor,
        "reset",
        side_effect=RuntimeError("Reset failed"),
    ):
        machine.reset()

    assert machine.get_status() == "FAULT"
    assert "reset failure" in machine.last_error


def test_fault_error_logging(machine, caplog):
    """Verify that hardware failures generate error logs."""

    machine.start()

    with (
        caplog.at_level(logging.ERROR),
        patch.object(
            machine.sensor,
            "detect",
            side_effect=TimeoutError("Sensor timeout"),
        ),
    ):
        machine.process_cube("RED")

    assert "SORTEX hardware fault" in caplog.text
    assert "Sensor timeout" in caplog.text


def test_recovery_logging(faulted_machine, caplog):
    """Verify successful recovery generates an information log."""

    with caplog.at_level(logging.INFO):
        faulted_machine.recover()

    assert "SORTEX machine recovered" in caplog.text
