import pytest

from src.ai_project_planner.planning import PlanningRequest


def test_planning_request_uses_defaults():
    request = PlanningRequest(project_name="Example project")
    request.validate()
    assert request.duration_days == 30
    assert request.phase_count == 5
    assert request.total_nominal_hours == 180


def test_custom_planning_request():
    request = PlanningRequest(
        project_name="Custom project",
        duration_days=60,
        working_hours_per_day=5,
        phase_count=6,
    )
    assert request.total_nominal_hours == 300


def test_blank_project_name_is_rejected():
    request = PlanningRequest(project_name="   ")
    with pytest.raises(ValueError, match="project_name"):
        request.validate()
