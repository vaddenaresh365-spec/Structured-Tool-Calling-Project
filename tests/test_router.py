import unittest
from offline_router import choose_tool_offline

class RouterTests(unittest.TestCase):
    def test_downtime_selection(self):
        result = choose_tool_offline("Calculate downtime for 5 hours at 2000 per hour")
        self.assertEqual(result["tool_name"], "calculate_downtime")

    def test_unrelated_request_does_not_call_tool(self):
        result = choose_tool_offline("Tell me a joke")
        self.assertIsNone(result["tool_name"])

if __name__ == "__main__":
    unittest.main()
