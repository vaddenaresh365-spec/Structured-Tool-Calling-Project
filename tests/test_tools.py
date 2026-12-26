import unittest
from tool_executor import execute_tool

class ToolTests(unittest.TestCase):
    def test_downtime(self):
        result = execute_tool("calculate_downtime", {"hours": 5.0, "cost_per_hour": 2000.0})
        self.assertEqual(result["result"]["total_cost"], 10000.0)

    def test_repair(self):
        result = execute_tool("estimate_repair_cost", {"parts_cost": 5000.0, "labour_cost": 3000.0})
        self.assertEqual(result["result"]["total_repair_cost"], 8000.0)

    def test_negative_value_rejected(self):
        result = execute_tool("calculate_downtime", {"hours": -1.0, "cost_per_hour": 2000.0})
        self.assertEqual(result["status"], "validation_error")

    def test_extra_argument_rejected(self):
        result = execute_tool("calculate_downtime", {"hours": 1.0, "cost_per_hour": 2.0, "extra": 1})
        self.assertEqual(result["status"], "validation_error")

    def test_unknown_tool(self):
        result = execute_tool("delete_everything", {})
        self.assertEqual(result["status"], "error")

if __name__ == "__main__":
    unittest.main()
