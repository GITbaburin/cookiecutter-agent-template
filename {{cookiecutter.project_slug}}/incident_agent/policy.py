ALLOWED_TOOLS: set[str] = set()

def check(tool_name: str) -> None:
    if tool_name not in ALLOWED_TOOLS:
        raise PermissionError(f"Tool '{tool_name}' is not allowed by policy")
