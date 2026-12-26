"""JSON tool schemas passed to the OpenAI-compatible tool-calling API."""
TOOLS = [
    {"type": "function", "function": {
        "name": "calculate_downtime",
        "description": "Calculate equipment downtime cost from hours and cost per hour.",
        "parameters": {"type": "object", "properties": {
            "hours": {"type": "number", "description": "Downtime hours"},
            "cost_per_hour": {"type": "number", "description": "Cost per hour in INR"}
        }, "required": ["hours", "cost_per_hour"], "additionalProperties": False}
    }},
    {"type": "function", "function": {
        "name": "estimate_repair_cost",
        "description": "Add parts cost and labour cost to estimate total repair cost.",
        "parameters": {"type": "object", "properties": {
            "parts_cost": {"type": "number", "description": "Parts cost in INR"},
            "labour_cost": {"type": "number", "description": "Labour cost in INR"}
        }, "required": ["parts_cost", "labour_cost"], "additionalProperties": False}
    }},
    {"type": "function", "function": {
        "name": "generate_summary",
        "description": "Create a short summary of a maintenance report.",
        "parameters": {"type": "object", "properties": {
            "report": {"type": "string", "description": "Full maintenance report"}
        }, "required": ["report"], "additionalProperties": False}
    }}
]
