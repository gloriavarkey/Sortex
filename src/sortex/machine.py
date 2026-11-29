
"""Core virtual sorting machine for the SORTEX system."""

from sortex.conveyor import Conveyor
from sortex.sensors import ColorSensor


class SortingMachine:
    """Simulates an industrial sorting machine."""

    def __init__(self):
        """Initialize the machine with default settings."""
        self.running = False
        self.speed = 70
        self.red_count = 0
        self.blue_count = 0
        self.rejected_count = 0

        self.sensor = ColorSensor()
        self.conveyor = Conveyor()

    def start(self):
        """Start the machine and conveyor."""
        self.running = True
        self.conveyor.start()

    def stop(self):
        """Stop the machine and conveyor."""
        self.running = False
        self.conveyor.stop()

    def get_status(self):
        """Return the current operational status."""
        return "RUNNING" if self.running else "STOPPED"

    def process_cube(self, color):
        """Detect, transport and sort a virtual cube."""

        if not self.running:
            return "STOPPED"

        if not self.conveyor.transport():
            return "STOPPED"

        detected_color = self.sensor.detect(color)

        if detected_color == "RED":
            self.red_count += 1
            return "RED"

        if detected_color == "BLUE":
            self.blue_count += 1
            return "BLUE"

        self.rejected_count += 1
        return "REJECTED"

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
        """Stop the machine and restore default settings."""
        self.running = False
        self.speed = 70
        self.red_count = 0
        self.blue_count = 0
        self.rejected_count = 0
        self.conveyor.reset()
