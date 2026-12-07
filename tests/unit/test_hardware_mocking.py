"""Hardware mocking tests for the SORTEX sorting system."""

from unittest.mock import MagicMock, Mock, call, patch

import pytest

from sortex.sensors import ColorSensor

pytestmark = pytest.mark.unit


# ==========================================================
# REUSABLE MOCK FIXTURES
# ==========================================================


@pytest.fixture
def mock_sensor(machine):
    """Replace the virtual sensor with a controlled mock."""

    sensor = Mock(spec_set=ColorSensor)

    # Default response from the mocked sensor.
    sensor.detect.return_value = "RED"

    machine.sensor = sensor

    return sensor


@pytest.fixture
def mock_conveyor(machine):
    """Temporarily replace the conveyor transport method."""

    with patch.object(
        machine.conveyor,
        "transport",
        return_value=True,
    ) as conveyor:
        yield conveyor


# ==========================================================
# SENSOR MOCKING TESTS
# ==========================================================


def test_mock_red_sensor(machine, mock_sensor):
    """Simulate detection of a red cube."""

    machine.start()

    mock_sensor.detect.return_value = "RED"

    result = machine.process_cube("virtual_cube")

    assert result == "RED"
    assert machine.red_count == 1
    assert machine.blue_count == 0

    mock_sensor.detect.assert_called_once_with("virtual_cube")


def test_mock_blue_sensor(machine, mock_sensor):
    """Simulate detection of a blue cube."""

    machine.start()

    mock_sensor.detect.return_value = "BLUE"

    result = machine.process_cube("virtual_cube")

    assert result == "BLUE"
    assert machine.blue_count == 1
    assert machine.red_count == 0

    mock_sensor.detect.assert_called_once()


def test_mock_unknown_sensor(machine, mock_sensor):
    """Verify rejection of an unknown sensor response."""

    machine.start()

    mock_sensor.detect.return_value = "UNKNOWN"

    result = machine.process_cube("virtual_cube")

    assert result == "REJECTED"
    assert machine.rejected_count == 1
    assert machine.red_count == 0
    assert machine.blue_count == 0


@pytest.mark.parametrize(
    "sensor_response",
    [None, "", "INVALID", "GREEN", 123],
)
def test_invalid_sensor_responses(
    machine,
    mock_sensor,
    sensor_response,
):
    """Reject unexpected sensor responses."""

    machine.start()

    mock_sensor.detect.return_value = sensor_response

    result = machine.process_cube("virtual_cube")

    assert result == "REJECTED"
    assert machine.rejected_count == 1
    assert machine.red_count == 0
    assert machine.blue_count == 0


def test_sensor_response_sequence(machine, mock_sensor):
    """Simulate a sequence of different sensor readings."""

    machine.start()

    mock_sensor.detect.side_effect = [
        "RED",
        "BLUE",
        "RED",
        "UNKNOWN",
    ]

    results = [
        machine.process_cube("cube_1"),
        machine.process_cube("cube_2"),
        machine.process_cube("cube_3"),
        machine.process_cube("cube_4"),
    ]

    assert results == [
        "RED",
        "BLUE",
        "RED",
        "REJECTED",
    ]

    assert machine.red_count == 2
    assert machine.blue_count == 1
    assert machine.rejected_count == 1

    assert mock_sensor.detect.call_count == 4


def test_sensor_call_arguments(machine, mock_sensor):
    """Verify the correct inputs are passed to the sensor."""

    machine.start()

    machine.process_cube("cube_1")
    machine.process_cube("cube_2")

    assert mock_sensor.detect.call_args_list == [
        call("cube_1"),
        call("cube_2"),
    ]


# ==========================================================
# CONVEYOR MOCKING TESTS
# ==========================================================


def test_mock_successful_transport(machine, mock_conveyor):
    """Simulate successful conveyor transportation."""

    machine.start()

    result = machine.process_cube("RED")

    assert result == "RED"
    assert machine.red_count == 1

    mock_conveyor.assert_called_once()


def test_mock_conveyor_failure(
    machine,
    mock_conveyor,
    mock_sensor,
):
    """Verify controlled fault after transportation failure."""

    machine.start()

    mock_conveyor.return_value = False

    result = machine.process_cube("RED")

    assert result == "FAULT"
    assert machine.get_status() == "FAULT"
    assert machine.red_count == 0
    assert machine.blue_count == 0
    assert machine.conveyor.running is False

    mock_sensor.detect.assert_not_called()

def test_intermittent_conveyor_failure(
    machine,
    mock_conveyor,
):
    """Verify controlled recovery after temporary failure."""

    machine.start()

    mock_conveyor.side_effect = [
        True,
        False,
        True,
    ]

    assert machine.process_cube("RED") == "RED"
    assert machine.process_cube("BLUE") == "FAULT"

    # Production is blocked while faulted.
    assert machine.process_cube("BLUE") == "FAULT"
    assert mock_conveyor.call_count == 2

    # Recover and explicitly restart.
    assert machine.recover() is True

    machine.start()

    assert machine.process_cube("BLUE") == "BLUE"

    assert machine.red_count == 1
    assert machine.blue_count == 1
    assert mock_conveyor.call_count == 3

# ==========================================================
# HARDWARE EXCEPTION TESTS
# ==========================================================


@pytest.mark.parametrize(
    "error_type",
    [ConnectionError, TimeoutError, RuntimeError],
)
def test_sensor_hardware_exception(
    machine,
    mock_sensor,
    error_type,
):
    """Verify controlled sensor exception handling."""

    machine.start()

    mock_sensor.detect.side_effect = error_type(
        "Simulated sensor failure"
    )

    result = machine.process_cube("RED")

    assert result == "FAULT"
    assert machine.get_status() == "FAULT"

    assert machine.red_count == 0
    assert machine.blue_count == 0
    assert machine.rejected_count == 0

    assert machine.running is False
    assert machine.conveyor.running is False

    assert "Simulated sensor failure" in machine.last_error

@pytest.mark.parametrize(
    "error_type",
    [ConnectionError, TimeoutError, RuntimeError],
)
def test_conveyor_hardware_exception(
    machine,
    mock_conveyor,
    mock_sensor,
    error_type,
):
    """Verify controlled conveyor exception handling."""

    machine.start()

    mock_conveyor.side_effect = error_type(
        "Simulated conveyor failure"
    )

    result = machine.process_cube("RED")

    assert result == "FAULT"
    assert machine.get_status() == "FAULT"

    assert machine.red_count == 0
    assert machine.blue_count == 0

    assert machine.running is False
    assert machine.conveyor.running is False

    assert "Simulated conveyor failure" in machine.last_error

    mock_sensor.detect.assert_not_called()

# ==========================================================
# HARDWARE INTERACTION TESTS
# ==========================================================


def test_no_hardware_calls_when_stopped(
    machine,
    mock_sensor,
    mock_conveyor,
):
    """Verify that stopped machines do not process cubes."""

    result = machine.process_cube("RED")

    assert result == "STOPPED"

    mock_sensor.detect.assert_not_called()
    mock_conveyor.assert_not_called()


def test_no_hardware_calls_when_paused(
    machine,
    mock_sensor,
    mock_conveyor,
):
    """Verify that paused machines do not process cubes."""

    machine.start()
    machine.pause()

    result = machine.process_cube("RED")

    assert result == "PAUSED"

    mock_sensor.detect.assert_not_called()
    mock_conveyor.assert_not_called()


def test_conveyor_start_called(machine):
    """Verify that machine startup starts the conveyor."""

    with patch.object(
        machine.conveyor,
        "start",
        wraps=machine.conveyor.start,
    ) as start_mock:

        machine.start()

        start_mock.assert_called_once()

        assert machine.conveyor.running is True


def test_conveyor_stop_called(machine):
    """Verify that stopping the machine stops the conveyor."""

    machine.start()

    with patch.object(
        machine.conveyor,
        "stop",
        wraps=machine.conveyor.stop,
    ) as stop_mock:

        machine.stop()

        stop_mock.assert_called_once()

        assert machine.conveyor.running is False


def test_conveyor_reset_called(machine):
    """Verify that machine reset also resets the conveyor."""

    machine.start()
    machine.process_cube("RED")

    with patch.object(
        machine.conveyor,
        "reset",
        wraps=machine.conveyor.reset,
    ) as reset_mock:

        machine.reset()

        reset_mock.assert_called_once()

        assert machine.conveyor.processed_count == 0
        assert machine.conveyor.running is False


def test_hardware_execution_order(machine):
    """Verify transportation happens before color detection."""

    hardware = MagicMock()

    hardware.transport.return_value = True
    hardware.detect.return_value = "RED"

    machine.start()

    with (
        patch.object(
            machine.conveyor,
            "transport",
            hardware.transport,
        ),
        patch.object(
            machine.sensor,
            "detect",
            hardware.detect,
        ),
    ):
        result = machine.process_cube("cube_1")

    assert result == "RED"

    assert hardware.mock_calls == [
        call.transport(),
        call.detect("cube_1"),
    ]


def test_mocked_batch_completion(machine, mock_sensor):
    """Verify batch completion with mocked sensor readings."""

    machine.configure_batch(2, 1)
    machine.start()

    mock_sensor.detect.side_effect = [
        "RED",
        "BLUE",
        "RED",
    ]

    for _ in range(3):
        machine.process_cube("virtual_cube")

    assert machine.red_count == 2
    assert machine.blue_count == 1
    assert machine.get_progress() == 100.0
    assert machine.get_status() == "COMPLETED"
    assert machine.conveyor.running is False

    assert mock_sensor.detect.call_count == 3
