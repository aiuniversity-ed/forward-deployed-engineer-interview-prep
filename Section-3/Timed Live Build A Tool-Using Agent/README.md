# Tool-Using Agent — Lecture 3.2

A small Python teaching project that demonstrates an agent selecting tools,
executing them, inspecting results, handling failures, and stopping explicitly.

## Features

- Three tools: safe calculator, sample knowledge search, simulated weather lookup
- Transparent tool selection and execution trace
- Exception handling with an honest failure response
- Explicit maximum tool-call limit
- Unit tests for success, failure, and unsupported requests

## Important scope note

This is a deterministic, rule-based teaching agent, not an LLM-powered autonomous
agent. It demonstrates the tool-calling architecture from the lecture slides:
receive task -> choose tool -> execute -> inspect result -> respond or stop.

For a production LLM agent, replace `choose_tool()` with model-driven tool
selection using structured tool schemas. Keep tool execution, validation,
permissions, error handling, logging, and stopping limits under application
control.

## Setup

Python 3.9+ is recommended. There are no third-party dependencies.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Run:
```bash
python main.py
```

## Try these prompts

- `calculate 25 * 4`
- `compute (12 + 8) / 2`
- `search remote work policy`
- `search annual leave`
- `weather in Bengaluru`
- `fail weather`
- `write me a poem`

`fail weather` deliberately triggers a simulated service outage so you can
demonstrate graceful failure handling.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Code map

- `main.py`: terminal interface
- `agent.py`: routing, tool execution loop, trace, error handling, stop rule
- `tools.py`: tool implementations and tool registry
- `tests/test_agent.py`: automated checks

## Interview narration

"The agent receives a task and chooses from a small, defined tool set. The
application validates the selection and executes the function. I inspect the
result before responding. If a tool raises an error, I report the failure and
stop rather than pretending it succeeded. I also enforce a maximum tool-call
limit to protect time and cost. This prototype uses deterministic routing; in
a production LLM agent, the model would select tools through structured
function-calling schemas, while execution and safety checks remain in code."

## Design trade-offs and limitations

- Deterministic routing is easy to inspect and reliable for a timed demo, but
  cannot understand arbitrary natural-language intent.
- Weather is simulated; it does not call a live weather service.
- Search uses a tiny hard-coded knowledge base.
- The current task flow invokes one tool per request. The loop and limit are
  explicit so a multi-step plan can be added as a next exercise.
- No authentication, authorization, external API integration, or production
  observability is included.
