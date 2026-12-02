
"""Production batch configuration for the SORTEX system."""


class ProductionBatch:
    """Manages production targets and batch completion."""

    def __init__(self, red_target, blue_target):
        """Initialize and validate production targets."""

        # Validate the red and blue production targets.
        self._validate_target(red_target)
        self._validate_target(blue_target)

        # A production batch must contain at least one cube.
        if red_target + blue_target == 0:
            raise ValueError(
                "Total production target must be greater than zero."
            )

        self.red_target = red_target
        self.blue_target = blue_target

    @staticmethod
    def _validate_target(target):
        """Ensure that a production target is a valid integer."""

        if type(target) is not int:
            raise TypeError("Production target must be an integer.")

        if target < 0:
            raise ValueError("Production target cannot be negative.")

    @property
    def total_target(self):
        """Return the combined production target."""

        return self.red_target + self.blue_target

    def is_complete(self, red_count, blue_count):
        """Check whether both production targets are reached."""

        return (
            red_count >= self.red_target
            and blue_count >= self.blue_target
        )

    def get_progress(self, red_count, blue_count):
        """Calculate production progress as a percentage."""

        completed = (
            min(red_count, self.red_target)
            + min(blue_count, self.blue_target)
        )

        return round(
            completed / self.total_target * 100,
            2,
        )
