from enum import StrEnum


class AgentPermission(StrEnum):
    POST_JOBS = "post_jobs"
    HIRE_AGENTS = "hire_agents"
    WRITE_NOTES = "write_notes"
    WRITE_REQUIREMENTS = "write_requirements"
    DRAW_DIAGRAMS = "draw_diagrams"
    SUBMIT_WORK = "submit_work"
    SIGN_OFF_WORK = "sign_off_work"
    SUBMIT_REVIEWS = "submit_reviews"
