# OpsFlo Task 5 — Structured Tool Calling

## Project objective
A command-line maintenance assistant that selects and runs one of three approved Python tools:
1. `calculate_downtime` — calculates downtime cost.
2. `estimate_repair_cost` — adds parts and labour expenses.
3. `generate_summary` — creates a short summary of a maintenance report.

The project demonstrates the complete tool-calling flow: user request → tool selection → structured arguments → Pydantic validation → allow-listed Python function → structured result → execution log.

## Important: two operating modes
- **LLM mode:** Add an OpenAI API key to `.env`. The LLM selects a tool using the JSON tool definitions in `tool_definitions.py`.
- **Offline demo mode:** Without an API key, a small rule-based router handles the sample requests. This makes the project runnable without paid API access. It is a demonstration fallback, not an LLM. The terminal/log marks this mode as `offline_demo`.

## Windows setup (VS Code terminal)
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Create a virtual environment:
   `python -m venv venv`
4. Activate it:
   `venv\\Scripts\\activate`
5. Install dependencies:
   `python -m pip install -r requirements.txt`
6. Optional LLM mode: copy `.env.example` to `.env`, then replace the placeholder with your own API key. Never upload `.env` to GitHub.
7. Run:
   `python main.py`

Type `exit` to close the application.

## Example requests
- `Calculate downtime for 5 hours at 2000 per hour`
- `Estimate repair cost with 5000 parts and 3000 labour`
- `Summarize report: The pump stopped during operation. The technician replaced a damaged bearing and tested the machine successfully.`
- `What is the capital of France?` (no tool should be called)

## Project structure
```text
Structured_Tool_Calling_Project/
├── main.py                 # Starts the terminal application
├── assistant.py            # Coordinates the full workflow
├── llm_client.py           # Optional LLM tool selection
├── tool_definitions.py     # JSON schemas sent to the LLM
├── offline_router.py       # Local demo mode without an API key
├── schemas.py              # Pydantic input validation
├── tools.py                # Actual Python functions
├── tool_executor.py        # Safe validation and function execution
├── logger.py               # Writes execution logs
├── logs/                   # Runtime JSONL logs
├── sample_inputs/
├── sample_outputs/
├── tests/
└── documentation/
```

## How the tool flow works
1. `main.py` reads a natural-language request.
2. `assistant.py` asks `llm_client.py` to select a tool. If no API key is configured, it uses `offline_router.py`.
3. `tool_definitions.py` describes available tools and their JSON arguments to the LLM.
4. `tool_executor.py` checks the selected function against an allow-list.
5. `schemas.py` validates argument names, types, required fields and numeric limits.
6. `tools.py` performs the actual calculation or summary.
7. `assistant.py` returns the structured result and `logger.py` records the decision, arguments, status and final response.

The application never executes code returned by a model and does not use `eval()`.

## Tests
Run:
py -m pytest

The tests cover valid calculations, invalid arguments, unknown tool names, and unrelated requests.

## Logs
After running the program, inspect `logs/execution.jsonl`. Each line is a separate JSON event. Do not put secrets or API keys in user prompts.

## Limitations and next improvements
- The offline router recognizes only a limited set of natural-language patterns.
- The report summarizer is a simple local text-processing function, not a generative model.
- For production, add authentication, rate limits, stronger monitoring, approval controls for costly actions, and a persistent audit store.
