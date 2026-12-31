"""Default product configuration and validation."""

from dataclasses import dataclass


@dataclass(frozen=True)
class PlannerDefaults:
    """Default settings used when a user omits optional planning inputs."""

    duration_days: int = 30
    working_hours_per_day: float = 6.0
    phase_count: int = 5
    subphases_per_phase: int = 4
    sub_subphases_per_subphase: int = 4
    components_per_subphase: int = 4
    default_provider: str = "ollama"
    default_model: str = "qwen2.5:1.5b"


DEFAULTS = PlannerDefaults()


def validate_positive_int(name: str, value: int) -> None:
    """Raise ValueError when a planning count is not a positive integer."""
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{name} must be a positive integer")


def validate_working_hours(value: float) -> None:
    """Validate daily working-hour capacity."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("working_hours_per_day must be a number")
    if value <= 0 or value > 24:
        raise ValueError("working_hours_per_day must be greater than 0 and at most 24")
