"""Minimal Streamlit entry point for the starter project."""

import streamlit as st

from .config import DEFAULTS
from .planning import PlanningRequest

st.set_page_config(page_title="AI Project Planner", page_icon="🗺️", layout="wide")
st.title("AI Project Planner")
st.caption("Starter interface — AI roadmap generation will be implemented in later phases.")

with st.form("project_setup"):
    project_name = st.text_input("Project name", placeholder="e.g. AI Project Planner")
    duration_days = st.number_input("Duration (days)", min_value=1, value=DEFAULTS.duration_days)
    hours_per_day = st.number_input(
        "Working hours per day", min_value=0.5, max_value=24.0,
        value=DEFAULTS.working_hours_per_day, step=0.5
    )
    phase_count = st.number_input("Number of phases", min_value=1, value=DEFAULTS.phase_count)
    submitted = st.form_submit_button("Validate project settings")

if submitted:
    try:
        request = PlanningRequest(
            project_name=project_name,
            duration_days=int(duration_days),
            working_hours_per_day=float(hours_per_day),
            phase_count=int(phase_count),
        )
        request.validate()
        st.success("Project settings are valid.")
        st.metric("Nominal available hours", f"{request.total_nominal_hours:g}")
        st.info("Roadmap generation is not implemented yet; this is the Phase 0 starter UI.")
    except ValueError as exc:
        st.error(str(exc))
