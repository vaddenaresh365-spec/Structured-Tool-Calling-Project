"""Coordinates model selection, validation, execution, and logging."""
from datetime import datetime, timezone
from logger import log_event
from tool_executor import execute_tool
from llm_client import choose_tool_with_llm
from offline_router import choose_tool_offline

class ToolCallingAssistant:
    def handle(self, user_query: str) -> dict:
        # The real LLM chooses a tool when an API key is configured.
        decision = choose_tool_with_llm(user_query)
        mode = "llm"
        if decision is None:
            decision = choose_tool_offline(user_query)
            mode = "offline_demo"

        log_event({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "user_query": user_query,
            "mode": mode,
            "model_decision": decision
        })

        if decision.get("tool_name") is None:
            message = decision.get("message", "I could not identify a supported task.")
            log_event({"timestamp": datetime.now(timezone.utc).isoformat(),
                       "user_query": user_query, "status": "no_tool",
                       "final_response": message})
            return {"message": message, "tool_result": None}

        result = execute_tool(decision["tool_name"], decision.get("arguments", {}))
        log_event({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "user_query": user_query,
            "tool_name": decision["tool_name"],
            "tool_arguments": decision.get("arguments", {}),
            "status": result["status"],
            "tool_result": result
        })
        if result["status"] == "success":
            message = f"{decision['tool_name']} completed successfully."
        else:
            message = result["error"]
        log_event({"timestamp": datetime.now(timezone.utc).isoformat(),
                   "user_query": user_query, "final_response": message})
        return {"message": message, "tool_result": result}
