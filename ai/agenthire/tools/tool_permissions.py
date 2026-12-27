from agenthire.models.agent_permission import AgentPermission


def permission_for_tool(tool_name: str) -> AgentPermission | None:
    return {
        "add_note": AgentPermission.WRITE_NOTES,
        "add_requirement": AgentPermission.WRITE_REQUIREMENTS,
        "draw_diagram": AgentPermission.DRAW_DIAGRAMS,
        "submit_work": AgentPermission.SUBMIT_WORK,
        "sign_off_work": AgentPermission.SIGN_OFF_WORK,
        "submit_review": AgentPermission.SUBMIT_REVIEWS,
    }.get(tool_name)
