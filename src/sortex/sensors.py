
"""Virtual color sensor for the SORTEX sorting system."""


class ColorSensor:
    """Simulates an industrial color detection sensor."""

    SUPPORTED_COLORS = {"RED", "BLUE"}

    def detect(self, color: str) -> str:
        """Detect and validate the color of a virtual cube."""

        if not isinstance(color, str):
            return "UNKNOWN"

        detected_color = color.strip().upper()

        if detected_color in self.SUPPORTED_COLORS:
            return detected_color

        return "UNKNOWN"
