from . import model_gateway, tools, policy
from .prompts import SYSTEM_PROMPT
from .schemas import ToolResult

class Orchestrator:
    def __init__(self):
        self.messages = []

    def run(self, user_input: str) -> str:
        self.messages.append({"role": "user", "content": user_input})
        while True:
            response = model_gateway.call(self.messages, tools.TOOL_SCHEMAS)
            if response.stop_reason == "end_turn":
                return response.content[0].text
            results = []
            for block in response.content:
                if block.type == "tool_use":
                    policy.check(block.name)
                    output = tools.dispatch(block.name, block.input)
                    results.append({"type": "tool_result", "tool_use_id": block.id, "content": output})
            self.messages.append({"role": "assistant", "content": response.content})
            self.messages.append({"role": "user", "content": results})
