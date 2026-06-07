TOOL_SCHEMAS = []  # Add tool dicts here

def dispatch(name: str, input: dict) -> str:
    raise NotImplementedError(f"Unknown tool: {name}")
