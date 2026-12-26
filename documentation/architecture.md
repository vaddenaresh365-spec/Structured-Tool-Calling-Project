# Architecture

```text
User request
    |
    v
assistant.py
    |
    +--> llm_client.py (LLM chooses a tool when API key is available)
    |          |
    |          +--> tool_definitions.py (tool names and JSON argument schemas)
    |
    +--> offline_router.py (local demonstration fallback)
    |
    v
tool_executor.py (allow-list + schema validation)
    |
    v
schemas.py (Pydantic)
    |
    v
tools.py (real Python functions)
    |
    v
Structured result
    |
    v
logger.py (decision, arguments, status, final response)
```
