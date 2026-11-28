
"""Core virtual sorting machine for the SORTEX system."""


class SortingMachine:
    """Simulates the basic state of an industrial sorting machine."""

    def __init__(self):
        """Initialize the machine with default settings."""
        self.running = False
        self.speed = 70
        self.red_count = 0
        self.blue_count = 0

    def start(self):
        """Start the sorting machine."""
        self.running = True

    def stop(self):
        """Stop the sorting machine."""
        self.running = False

    def get_status(self):
        """Return the current operational status."""
        return "RUNNING" if self.running else "STOPPED"

    def reset(self):
        """Stop the machine and restore default settings."""
        self.running = False
        self.speed = 70
        self.red_count = 0
        self.blue_count = 0
