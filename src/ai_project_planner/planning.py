"""Initial planning-input normalization (no AI provider calls yet)."""

from dataclasses import dataclass
from .config import DEFAULTS, validate_positive_int, validate_working_hours


@dataclass(frozen=True)
class PlanningRequest:
    project_name: str
    duration_days: int = DEFAULTS.duration_days
    working_hours_per_day: float = DEFAULTS.working_hours_per_day
    phase_count: int = DEFAULTS.phase_count
    subphases_per_phase: int = DEFAULTS.subphases_per_phase
    sub_subphases_per_subphase: int = DEFAULTS.sub_subphases_per_subphase
    components_per_subphase: int = DEFAULTS.components_per_subphase

    def validate(self) -> None:
        if not self.project_name.strip():
            raise ValueError("project_name cannot be empty")
        for field_name in (
            "duration_days",
            "phase_count",
            "subphases_per_phase",
            "sub_subphases_per_subphase",
            "components_per_subphase",
        ):
            validate_positive_int(field_name, getattr(self, field_name))
        validate_working_hours(self.working_hours_per_day)

    @property
    def total_nominal_hours(self) -> float:
        self.validate()
        return self.duration_days * self.working_hours_per_day
