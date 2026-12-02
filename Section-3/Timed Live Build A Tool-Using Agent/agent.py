import re


class ToolUsingAgent:
    """A transparent, rule-routed tool agent for teaching tool execution.

    The router is deterministic, not an LLM. This keeps the tool-calling loop
    inspectable and dependable for a short live-build demonstration.
    """

    def __init__(self, tools, max_tool_calls=3):
        if max_tool_calls < 1:
            raise ValueError("max_tool_calls must be at least 1.")
        self.tools = tools
        self.max_tool_calls = max_tool_calls

    def choose_tool(self, request):
        text = request.strip()
        lower = text.lower()

        if lower.startswith("fail weather"):
            location = text[len("fail weather"):].strip() or "fail-service"
            return "weather", location

        if any(word in lower for word in ("weather", "temperature", "forecast")):
            match = re.search(r"\b(?:in|for)\s+(.+)$", text, re.IGNORECASE)
            location = match.group(1).strip(" ?.!") if match else "Bengaluru"
            return "weather", location

        if any(word in lower for word in ("calculate", "what is", "compute")):
            expression = re.sub(
                r"^\s*(calculate|compute|what is)\s*",
                "",
                text,
                flags=re.IGNORECASE
            ).strip(" ?=")
            return "calculator", expression

        if any(word in lower for word in ("search", "policy", "leave", "expense", "remote work")):
            query = re.sub(r"^\s*search\s*", "", text, flags=re.IGNORECASE).strip()
            return "knowledge_search", query

        return None, None

    def run(self, request):
        calls = 0
        trace = []

        if not request.strip():
            return {
                "response": "Please enter a task.",
                "status": "no_task",
                "tool_calls": 0,
                "trace": trace,
            }

        # One selected tool is sufficient for this small teaching agent.
        # The loop and hard cap make the stopping rule explicit and extensible.
        while calls < self.max_tool_calls:
            tool_name, tool_input = self.choose_tool(request)

            if tool_name is None:
                return {
                    "response": "I don't have a suitable tool for that request. Try a calculation, policy search, or weather query.",
                    "status": "no_tool",
                    "tool_calls": calls,
                    "trace": trace,
                }

            tool = self.tools.get(tool_name)
            if tool is None:
                return {
                    "response": f"The selected tool '{tool_name}' is not available.",
                    "status": "tool_missing",
                    "tool_calls": calls,
                    "trace": trace,
                }

            calls += 1
            trace.append({"step": "selected", "tool": tool_name, "input": tool_input})

            try:
                result = tool["function"](tool_input)
                trace.append({"step": "completed", "tool": tool_name, "result": result})
                return {
                    "response": result,
                    "status": "success",
                    "tool_calls": calls,
                    "trace": trace,
                }
            except Exception as exc:
                error_message = f"{type(exc).__name__}: {exc}"
                trace.append({"step": "failed", "tool": tool_name, "error": error_message})
                return {
                    "response": (
                        f"The {tool_name} tool failed: {exc} "
                        "I could not complete this request, so I am stopping rather than claiming success."
                    ),
                    "status": "tool_error",
                    "tool_calls": calls,
                    "trace": trace,
                }

        return {
            "response": "Stopped because the maximum tool-call limit was reached.",
            "status": "max_calls_reached",
            "tool_calls": calls,
            "trace": trace,
        }
