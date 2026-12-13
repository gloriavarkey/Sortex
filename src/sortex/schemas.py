"""Request validation models for the SORTEX REST API."""

from pydantic import BaseModel, ConfigDict, Field, model_validator


class BatchConfiguration(BaseModel):
    """Validate production batch configuration."""

    model_config = ConfigDict(extra="forbid")

    # Production targets must be non-negative integers.
    red_target: int = Field(ge=0, strict=True)
    blue_target: int = Field(ge=0, strict=True)

    @model_validator(mode="after")
    def validate_total_target(self):
        """Ensure the batch contains at least one cube."""

        if self.red_target + self.blue_target == 0:
            raise ValueError(
                "Total production target must be greater than zero."
            )

        return self


class SpeedConfiguration(BaseModel):
    """Validate machine speed configuration."""

    model_config = ConfigDict(extra="forbid")

    # Speed must be an integer between 0 and 100.
    speed: int = Field(ge=0, le=100, strict=True)


class CubeInput(BaseModel):
    """Validate a virtual cube submitted to the machine."""

    model_config = ConfigDict(extra="forbid")

    # Accept a string representing the cube color.
    color: str = Field(strict=True)

