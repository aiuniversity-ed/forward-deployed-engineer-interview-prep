import unittest
from agent import ToolUsingAgent
from tools import build_tools


class AgentTests(unittest.TestCase):
    def setUp(self):
        self.agent = ToolUsingAgent(build_tools(), max_tool_calls=2)

    def test_calculator_tool(self):
        result = self.agent.run("calculate 25 * 4")
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["response"], "100")
        self.assertEqual(result["tool_calls"], 1)

    def test_knowledge_search_tool(self):
        result = self.agent.run("search remote work policy")
        self.assertEqual(result["status"], "success")
        self.assertIn("two days", result["response"])

    def test_weather_tool(self):
        result = self.agent.run("weather in Bengaluru")
        self.assertEqual(result["status"], "success")
        self.assertIn("Bengaluru", result["response"])

    def test_tool_failure_is_reported(self):
        result = self.agent.run("fail weather")
        self.assertEqual(result["status"], "tool_error")
        self.assertIn("failed", result["response"].lower())
        self.assertEqual(result["tool_calls"], 1)

    def test_unknown_request_does_not_call_tool(self):
        result = self.agent.run("write me a poem")
        self.assertEqual(result["status"], "no_tool")
        self.assertEqual(result["tool_calls"], 0)


if __name__ == "__main__":
    unittest.main()
