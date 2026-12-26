"""Safe allow-listed tool execution. Never uses eval() or generated code."""
from pydantic import ValidationError
from schemas import DowntimeInput, RepairCostInput, SummaryInput
from tools import calculate_downtime, estimate_repair_cost, generate_summary

TOOL_REGISTRY = {
    "calculate_downtime": (DowntimeInput, calculate_downtime),
    "estimate_repair_cost": (RepairCostInput, estimate_repair_cost),
    "generate_summary": (SummaryInput, generate_summary),
}

def execute_tool(tool_name: str, arguments: dict) -> dict:
    if tool_name not in TOOL_REGISTRY:
        return {"tool_name": tool_name, "status": "error",
                "error": "Unknown tool. No function was executed."}
    schema, function = TOOL_REGISTRY[tool_name]
    try:
        validated = schema.model_validate(arguments)
        result = function(**validated.model_dump())
        return {"tool_name": tool_name, "status": "success", "result": result}
    except ValidationError as exc:
        return {"tool_name": tool_name, "status": "validation_error",
                "error": "Arguments did not pass validation.",
                "details": exc.errors(include_url=False)}
    except (TypeError, ValueError) as exc:
        return {"tool_name": tool_name, "status": "execution_error", "error": str(exc)}
