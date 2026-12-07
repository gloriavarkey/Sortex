"""Core virtual sorting machine for the SORTEX system."""

import logging

from sortex.batch import ProductionBatch
from sortex.conveyor import Conveyor
from sortex.sensors import ColorSensor

# Logger for machine events and hardware failures.
logger = logging.getLogger(__name__)


class SortingMachine:
    """Simulates an industrial sorting machine."""

    def __init__(self):
        """Initialize machine components and production state."""

        self.running = False
        self.paused = False
        self.completed = False

        # Day 6: Hardware fault information.
        self.faulted = False
        self.last_error = None
        self.fault_count = 0

        self.speed = 70

        self.red_count = 0
        self.blue_count = 0
        self.rejected_count = 0

        self.sensor = ColorSensor()
        self.conveyor = Conveyor()

        self.batch = None

    def configure_batch(self, red_target, blue_target):
        """Configure a new production batch."""

        if self.faulted:
            raise RuntimeError(
                "Recover the machine before configuring a batch."
            )

        if self.running or self.paused:
            raise RuntimeError(
                "Cannot configure a batch during production."
            )

        # Validate before modifying the current configuration.
        batch = ProductionBatch(red_target, blue_target)

        self.batch = batch

        self.red_count = 0
        self.blue_count = 0
        self.rejected_count = 0

        self.completed = False

        self.conveyor.reset()

    def set_speed(self, speed):
        """Validate and update the machine speed."""

        if type(speed) is not int:
            raise TypeError("Speed must be an integer.")

        if not 0 <= speed <= 100:
            raise ValueError(
                "Speed must be between 0 and 100."
            )

        self.speed = speed

    def start(self):
        """Start production unless completed or faulted."""

        if self.completed or self.faulted:
            return

        try:
            self.conveyor.start()

        except (OSError, RuntimeError) as error:
            self._enter_fault(
                f"Conveyor startup failure: {error}"
            )
            return

        self.running = True
        self.paused = False

    def stop(self):
        """Stop production and the virtual conveyor."""

        self.running = False
        self.paused = False

        try:
            self.conveyor.stop()

        except (OSError, RuntimeError) as error:
            self._enter_fault(
                f"Conveyor shutdown failure: {error}"
            )

    def pause(self):
        """Temporarily suspend production."""

        if self.running:
            self.running = False
            self.paused = True

            try:
                self.conveyor.stop()

            except (OSError, RuntimeError) as error:
                self._enter_fault(
                    f"Conveyor pause failure: {error}"
                )

    def resume(self):
        """Resume previously paused production."""

        if self.paused and not self.faulted:
            self.start()

    def get_status(self):
        """Return the current operational state."""

        # Faults take priority over other machine states.
        if self.faulted:
            return "FAULT"

        if self.completed:
            return "COMPLETED"

        if self.paused:
            return "PAUSED"

        if self.running:
            return "RUNNING"

        return "STOPPED"

    def process_cube(self, color):
        """Process a virtual cube with hardware fault handling."""

        if not self.running:
            return self.get_status()

        # Step 1: Attempt conveyor transportation.
        try:
            transported = self.conveyor.transport()

        except (OSError, RuntimeError) as error:
            self._enter_fault(
                f"Conveyor failure: {error}"
            )
            return "FAULT"

        if not transported:
            self._enter_fault(
                "Conveyor transportation failed."
            )
            return "FAULT"

        # Step 2: Attempt color detection.
        try:
            detected_color = self.sensor.detect(color)

        except (OSError, RuntimeError) as error:
            self._enter_fault(
                f"Sensor failure: {error}"
            )
            return "FAULT"

        # Step 3: Update production counters.
        if detected_color == "RED":

            if (
                self.batch is not None
                and self.red_count >= self.batch.red_target
            ):
                self.rejected_count += 1
                return "REJECTED"

            self.red_count += 1

        elif detected_color == "BLUE":

            if (
                self.batch is not None
                and self.blue_count >= self.batch.blue_target
            ):
                self.rejected_count += 1
                return "REJECTED"

            self.blue_count += 1

        else:
            self.rejected_count += 1
            return "REJECTED"

        # Step 4: Check production completion.
        self._check_batch_completion()

        if self.faulted:
            return "FAULT"

        return detected_color

    def _enter_fault(self, message):
        """Record a hardware fault and attempt to stop production."""

        self.running = False
        self.paused = False

        self.faulted = True
        self.last_error = message
        self.fault_count += 1

        # Attempt to stop the conveyor.
        # Avoid calling self.stop() here to prevent recursion.
        try:
            self.conveyor.stop()

        except (OSError, RuntimeError) as error:
            self.last_error = (
                f"{message}; conveyor stop failed: {error}"
            )

        logger.error(
            "SORTEX hardware fault: %s",
            self.last_error,
        )

    def recover(self):
        """Clear a fault without deleting production data."""

        if not self.faulted:
            return False

        # Confirm that the virtual conveyor can be stopped.
        try:
            self.conveyor.stop()

        except (OSError, RuntimeError) as error:
            self.last_error = (
                f"Recovery failed: {error}"
            )

            logger.error("%s", self.last_error)

            return False

        self.running = False
        self.paused = False
        self.faulted = False
        self.last_error = None

        logger.info("SORTEX machine recovered.")

        # Recovery does not automatically restart production.
        return True

    def get_fault_info(self):
        """Return current hardware fault information."""

        return {
            "faulted": self.faulted,
            "last_error": self.last_error,
            "fault_count": self.fault_count,
        }

    def _check_batch_completion(self):
        """Stop production when all batch targets are reached."""

        if self.batch is not None:
            if self.batch.is_complete(
                self.red_count,
                self.blue_count,
            ):
                self.completed = True
                self.stop()

    def get_progress(self):
        """Return the current batch completion percentage."""

        if self.batch is None:
            return 0.0

        return self.batch.get_progress(
            self.red_count,
            self.blue_count,
        )

    def get_statistics(self):
        """Return production counters."""

        return {
            "red": self.red_count,
            "blue": self.blue_count,
            "rejected": self.rejected_count,
            "total": (
                self.red_count
                + self.blue_count
                + self.rejected_count
            ),
        }

    def reset(self):
        """Reset machine configuration and production data."""

        # Do not clear the fault until reset succeeds.
        self.running = False
        self.paused = False

        try:
            self.conveyor.reset()

        except (OSError, RuntimeError) as error:
            self._enter_fault(
                f"Conveyor reset failure: {error}"
            )
            return

        self.completed = False
        self.faulted = False
        self.last_error = None
        self.fault_count = 0

        self.speed = 70

        self.red_count = 0
        self.blue_count = 0
        self.rejected_count = 0

        self.batch = None
