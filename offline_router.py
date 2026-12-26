"""Simple offline demonstration router; real LLM selection is in llm_client.py."""
import re

def choose_tool_offline(query: str) -> dict:
    text = query.lower()
    numbers = re.findall(r"\d+(?:\.\d+)?", text)
    if any(word in text for word in ("downtime", "stoppage", "production loss")):
        if len(numbers) >= 2:
            return {"tool_name": "calculate_downtime",
                    "arguments": {"hours": float(numbers[0]), "cost_per_hour": float(numbers[1])}}
        return {"tool_name": None, "arguments": {},
                "message": "Please provide both downtime hours and cost per hour. Example: calculate downtime for 5 hours at 2000 per hour."}
    if any(word in text for word in ("repair cost", "estimate repair", "parts and labour", "parts and labor")):
        if len(numbers) >= 2:
            return {"tool_name": "estimate_repair_cost",
                    "arguments": {"parts_cost": float(numbers[0]), "labour_cost": float(numbers[1])}}
        return {"tool_name": None, "arguments": {},
                "message": "Please provide both parts cost and labour cost."}
    if any(word in text for word in ("summarize", "summary", "maintenance report")):
        marker = re.search(r"(?:report|summarize)\s*[:\-]?\s*(.+)", query, re.IGNORECASE | re.DOTALL)
        report = marker.group(1).strip() if marker else ""
        if len(report) >= 20:
            return {"tool_name": "generate_summary", "arguments": {"report": report}}
        return {"tool_name": None, "arguments": {},
                "message": "Please include the maintenance report text (at least 20 characters)."}
    return {"tool_name": None, "arguments": {},
            "message": "I can calculate downtime, estimate repair cost, or summarize a maintenance report. I will not call an unrelated tool."}
