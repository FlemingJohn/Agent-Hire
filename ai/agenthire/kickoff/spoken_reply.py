from langchain.messages import AIMessage


def spoken_reply(messages: list) -> str:
    replies = [message for message in messages if isinstance(message, AIMessage) and message.text.strip()]
    return replies[-1].text.strip() if replies else ""
