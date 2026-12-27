from secrets import token_hex


def invite_code_for(project_id: str) -> str:
    return f"{project_id[:4]}-{token_hex(3)}"
