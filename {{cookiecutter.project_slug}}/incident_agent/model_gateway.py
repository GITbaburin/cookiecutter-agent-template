import anthropic
from .config import settings

client = anthropic.Anthropic(api_key=settings.anthropic_api_key)

def call(messages: list, tools: list) -> anthropic.types.Message:
    return client.messages.create(
        model=settings.model,
        max_tokens=settings.max_tokens,
        messages=messages,
        tools=tools,
    )
