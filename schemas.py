"""Pydantic schemas validate arguments before Python tools are executed."""
from pydantic import BaseModel, Field, ConfigDict

class StrictInput(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

class DowntimeInput(StrictInput):
    hours: float = Field(ge=0, le=100000, description="Equipment downtime in hours")
    cost_per_hour: float = Field(ge=0, le=100000000, description="Cost per downtime hour")

class RepairCostInput(StrictInput):
    parts_cost: float = Field(ge=0, le=100000000, description="Cost of replacement parts")
    labour_cost: float = Field(ge=0, le=100000000, description="Repair labour cost")

class SummaryInput(StrictInput):
    report: str = Field(min_length=20, max_length=10000,
                        description="Maintenance report text to summarize")
