from fastapi import HTTPException


def project_elsewhere(detail: str) -> HTTPException:
    return HTTPException(status_code=404, detail=detail, headers={"X-AgentHire-Elsewhere": "yes"})
