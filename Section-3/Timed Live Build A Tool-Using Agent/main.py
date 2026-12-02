from agent import ToolUsingAgent
from tools import build_tools

def main():
    agent = ToolUsingAgent(build_tools(), max_tool_calls=3)

    print("\nTool-Using Agent")
    print("Try: calculate 25 * 4")
    print("Try: search remote work policy")
    print("Try: weather in Bengaluru")
    print("Try: fail weather")
    print("Type 'exit' to quit.\n")

    while True:
        request = input("You: ").strip()
        if request.lower() in {"exit", "quit"}:
            print("Agent: Goodbye!")
            break
        if not request:
            continue

        result = agent.run(request)
        print(f"\nAgent: {result['response']}")
        print(f"Tool calls: {result['tool_calls']}")
        print(f"Status: {result['status']}\n")

if __name__ == "__main__":
    main()
