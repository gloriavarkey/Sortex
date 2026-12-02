"""Core virtual sorting machine for the SORTEX system."""

from sortex.batch import ProductionBatch
from sortex.conveyor import Conveyor
from sortex.sensors import ColorSensor


class SortingMachine:
    """Simulates an industrial sorting machine."""

    def __init__(self):
        """Initialize the machine with default settings."""

        self.running = False
        self.paused = False
        self.completed = False

        self.speed = 70

        self.red_count = 0
        self.blue_count = 0
        self.rejected_count = 0

        self.sensor = ColorSensor()
        self.conveyor = Conveyor()

        # No production batch is configured initially.
        self.batch = None

    def configure_batch(self, red_target, blue_target):
        """Configure a new production batch."""

        if self.running or self.paused:
            raise RuntimeError(
                "Cannot configure a batch during production."
            )

        # Validate the new batch before changing machine data.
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
            raise ValueError("Speed must be between 0 and 100.")

        self.speed = speed

    def start(self):
        """Start the machine and conveyor."""

        # Completed batches cannot be restarted.
        if self.completed:
            return

        self.running = True
        self.paused = False

        self.conveyor.start()

    def stop(self):
        """Stop the machine and conveyor."""

        self.running = False
        self.paused = False

        self.conveyor.stop()

    def pause(self):
        """Temporarily suspend machine operations."""

        if self.running:
            self.running = False
            self.paused = True

            self.conveyor.stop()

    def resume(self):
        """Resume a paused machine."""

        if self.paused:
            self.start()

    def get_status(self):
        """Return the current operational status."""

        if self.completed:
            return "COMPLETED"

        if self.paused:
            return "PAUSED"

        if self.running:
            return "RUNNING"

        return "STOPPED"

    def process_cube(self, color):
        """Detect, transport and sort a virtual cube."""

        # Prevent processing when the machine is inactive.
        if not self.running:
            return self.get_status()

        # Verify that the conveyor can transport the cube.
        if not self.conveyor.transport():
            return "STOPPED"

        detected_color = self.sensor.detect(color)

        if detected_color == "RED":

            # Prevent sorting beyond the red target.
            if (
                self.batch is not None
                and self.red_count >= self.batch.red_target
            ):
                self.rejected_count += 1
                return "REJECTED"

            self.red_count += 1

        elif detected_color == "BLUE":

            # Prevent sorting beyond the blue target.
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

        # Check whether the production batch is complete.
        self._check_batch_completion()

        return detected_color

    def _check_batch_completion(self):
        """Automatically stop a completed production batch."""

        if self.batch is not None:
            if self.batch.is_complete(
                self.red_count,
                self.blue_count,
            ):
                self.stop()
                self.completed = True

    def get_progress(self):
        """Return the current production progress."""

        if self.batch is None:
            return 0.0

        return self.batch.get_progress(
            self.red_count,
            self.blue_count,
        )

    def get_statistics(self):
        """Return the current sorting statistics."""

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
        """Restore the machine to its initial state."""

        self.running = False
        self.paused = False
        self.completed = False

        self.speed = 70

        self.red_count = 0
        self.blue_count = 0
        self.rejected_count = 0

        self.batch = None

        self.conveyor.reset()
