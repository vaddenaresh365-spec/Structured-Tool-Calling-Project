# Assumptions
- This is a local educational demonstration for maintenance operations.
- Currency is INR.
- Downtime cost equals hours multiplied by cost per hour.
- Repair cost equals parts cost plus labour cost.
- Summary generation is a deterministic local text-processing example.
- The LLM chooses a tool; Python performs the actual operation.
- Tool arguments are validated before execution.
- Requests outside the three supported tasks should not trigger a tool.
