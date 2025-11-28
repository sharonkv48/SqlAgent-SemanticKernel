import unittest
import asyncio
from core.kernel_builder import build_kernel
from agents.orchestrator import Orchestrator

class TestSqlAgent(unittest.TestCase):
    def setUp(self):
        """Initialize the kernel and orchestrator before each test."""
        self.kernel = build_kernel()
        self.orchestrator = Orchestrator(self.kernel)

    def test_orchestrator_routing(self):
        """Test if the orchestrator can identify intents (requires LLM call)."""
        loop = asyncio.get_event_loop()
        
        # Test Schema Intent
        response = loop.run_until_complete(
            self.orchestrator._get_intent("What tables are in the database?")
        )
        self.assertIn("SCHEMA_SPECIALIST", response)

        # Test SQL Intent
        response = loop.run_until_complete(
            self.orchestrator._get_intent("Show me the top 5 employees.")
        )
        self.assertIn("SQL_SPECIALIST", response)

    def test_end_to_end_flow(self):
        """A smoke test for a full request."""
        loop = asyncio.get_event_loop()
        response = loop.run_until_complete(
            self.orchestrator.process_request("What columns are in the recruitment_data table?")
        )
        self.assertIsInstance(response, str)
        self.assertTrue(len(response) > 0)

if __name__ == "__main__":
    unittest.main()