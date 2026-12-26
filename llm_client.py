"""Optional real LLM tool selection. Returns None when not configured or unavailable."""
import json
import os
from tool_definitions import TOOLS

def choose_tool_with_llm(user_query: str):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content":
                 "You are a maintenance operations assistant. Select a tool only when the "
                 "user request clearly requires one. Do not invent missing numbers or report text. "
                 "If required information is missing or the request is unrelated, do not call a tool."},
                {"role": "user", "content": user_query}
            ],
            tools=TOOLS,
            tool_choice="auto"
        )
        message = response.choices[0].message
        if not message.tool_calls:
            return {"tool_name": None, "arguments": {},
                    "message": message.content or "No supported tool is needed."}
        call = message.tool_calls[0]
        return {"tool_name": call.function.name,
                "arguments": json.loads(call.function.arguments)}
    except Exception:
        # Keep the CLI usable if API configuration/network/provider is unavailable.
        return None
