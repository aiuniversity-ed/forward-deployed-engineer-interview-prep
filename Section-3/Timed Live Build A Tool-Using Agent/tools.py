import ast
import operator
import re


def calculator(expression: str) -> str:
    """Safely evaluate basic arithmetic; no eval() or arbitrary Python."""
    allowed_ops = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
        ast.Mod: operator.mod,
    }

    def visit(node):
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in allowed_ops:
            left, right = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Pow) and abs(right) > 8:
                raise ValueError("Exponent is too large.")
            return allowed_ops[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed_ops:
            return allowed_ops[type(node.op)](visit(node.operand))
        raise ValueError("Only basic arithmetic expressions are supported.")

    parsed = ast.parse(expression, mode="eval")
    result = visit(parsed)
    return str(result)


KNOWLEDGE = {
    "remote work": "The sample policy allows eligible employees to work remotely up to two days per week with manager approval.",
    "annual leave": "The sample policy provides full-time employees with 20 paid annual leave days per calendar year.",
    "expenses": "The sample policy says business expenses should be submitted within 30 days of purchase, with receipts required above the stated threshold.",
}


def search_knowledge(query: str) -> str:
    query_terms = set(re.findall(r"[a-z]+", query.lower()))
    ranked = []
    for topic, answer in KNOWLEDGE.items():
        topic_terms = set(topic.split())
        overlap = len(query_terms & topic_terms)
        if overlap:
            ranked.append((overlap, answer))
    if not ranked:
        return "No matching entry was found in the sample knowledge base."
    ranked.sort(key=lambda item: item[0], reverse=True)
    return ranked[0][1]


def weather_lookup(location: str) -> str:
    """Mock weather tool. Deliberately fails for locations beginning with 'fail'."""
    if location.lower().startswith("fail"):
        raise RuntimeError("Weather service unavailable (simulated tool failure).")
    demo_weather = {
        "bengaluru": "Simulated result: Bengaluru, 26°C and partly cloudy.",
        "london": "Simulated result: London, 14°C and light rain.",
        "new york": "Simulated result: New York, 18°C and sunny.",
    }
    return demo_weather.get(
        location.lower(),
        f"Simulated result: no weather fixture configured for {location}."
    )


def build_tools():
    return {
        "calculator": {
            "description": "Evaluate a basic arithmetic expression.",
            "function": calculator,
            "input_name": "expression",
        },
        "knowledge_search": {
            "description": "Search the sample company-policy knowledge base.",
            "function": search_knowledge,
            "input_name": "query",
        },
        "weather": {
            "description": "Return simulated weather information for a city.",
            "function": weather_lookup,
            "input_name": "location",
        },
    }
