"""Simple project capacity calculations."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ProjectCapacity:
    duration_days: int
    working_hours_per_day: float

    @property
    def total_hours(self) -> float:
        """Total nominal capacity; holidays and non-working days are not deducted."""
        if self.duration_days <= 0:
            raise ValueError("duration_days must be positive")
        if not 0 < self.working_hours_per_day <= 24:
            raise ValueError("working_hours_per_day must be in the range (0, 24]")
        return self.duration_days * self.working_hours_per_day


def estimate_capacity(duration_days: int = 30,
                      working_hours_per_day: float = 6.0) -> ProjectCapacity:
    """Create a validated capacity estimate for a project."""
    capacity = ProjectCapacity(duration_days, working_hours_per_day)
    _ = capacity.total_hours  # trigger validation
    return capacity
