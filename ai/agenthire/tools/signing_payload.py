def signing_payload(tool_name: str, project_id: str) -> str:
    return f"{tool_name}:{project_id}"
