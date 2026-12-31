import pytest

from src.ai_project_planner.config import (
    DEFAULTS,
    validate_positive_int,
    validate_working_hours,
)


def test_default_configuration():
    assert DEFAULTS.duration_days == 30
    assert DEFAULTS.working_hours_per_day == 6
    assert DEFAULTS.phase_count == 5
    assert DEFAULTS.default_provider == "ollama"
    assert DEFAULTS.default_model == "qwen2.5:1.5b"


@pytest.mark.parametrize("value", [0, -1, 1.5, True])
def test_positive_integer_rejects_invalid_values(value):
    with pytest.raises(ValueError):
        validate_positive_int("phase_count", value)


@pytest.mark.parametrize("value", [0, -2, 24.1, True])
def test_working_hours_rejects_invalid_values(value):
    with pytest.raises(ValueError):
        validate_working_hours(value)
