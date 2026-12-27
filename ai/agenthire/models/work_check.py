from pydantic import BaseModel


class WorkCheck(BaseModel):
    test_name: str
    passed: bool
    detail: str
