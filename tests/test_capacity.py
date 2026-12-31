import pytest

from src.ai_project_planner.capacity import estimate_capacity


def test_default_capacity_is_180_hours():
    capacity = estimate_capacity()
    assert capacity.total_hours == 180


def test_custom_capacity():
    capacity = estimate_capacity(duration_days=45, working_hours_per_day=7)
    assert capacity.total_hours == 315


def test_invalid_duration_is_rejected():
    with pytest.raises(ValueError):
        estimate_capacity(duration_days=0)
