"""The actual Python functions available to the assistant."""

def calculate_downtime(hours: float, cost_per_hour: float) -> dict:
    total = round(hours * cost_per_hour, 2)
    return {"hours": hours, "cost_per_hour": cost_per_hour, "total_cost": total,
            "currency": "INR"}

def estimate_repair_cost(parts_cost: float, labour_cost: float) -> dict:
    total = round(parts_cost + labour_cost, 2)
    return {"parts_cost": parts_cost, "labour_cost": labour_cost,
            "total_repair_cost": total, "currency": "INR"}

def generate_summary(report: str) -> dict:
    """A deterministic local summarizer; no external AI call is required."""
    cleaned = " ".join(report.split()).replace("this maintenance report:", "").strip()
    sentences = [part.strip() for part in cleaned.replace("! ", ". ").replace("? ", ". ").split(".")
                 if part.strip()]
    summary = ". ".join(sentences[:2])
    if summary and not summary.endswith("."):
        summary += "."
    return {"summary": summary, "source_character_count": len(report)}
