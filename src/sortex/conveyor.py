
"""Virtual conveyor for the SORTEX sorting system."""


class Conveyor:
    """Simulates an industrial conveyor belt."""

    def __init__(self):
        """Initialize the conveyor."""
        self.running = False
        self.processed_count = 0

    def start(self):
        """Start the conveyor belt."""
        self.running = True

    def stop(self):
        """Stop the conveyor belt."""
        self.running = False

    def transport(self):
        """Transport a cube when the conveyor is running."""
        if not self.running:
            return False

        self.processed_count += 1
        return True

    def reset(self):
        """Reset the conveyor to its initial state."""
        self.running = False
        self.processed_count = 0
