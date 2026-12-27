from uuid import uuid4

from langchain.messages import AIMessage, ToolCall


def tool_call_message(*calls: tuple[str, dict]) -> AIMessage:
    return AIMessage(
        content="",
        tool_calls=[ToolCall(name=name, args=arguments, id=f"call-{uuid4().hex[:8]}") for name, arguments in calls],
    )
