"""Offline reproducibility and safety tests."""
import json
import unittest
from unittest.mock import patch
import incident_agent as solution
from common import json_ready

class ProjectTests(unittest.TestCase):
    def test_reproducible_demo(self):
        result=json_ready(solution.run())
        self.assertIn("evaluation",result)
        self.assertIn("decision",result)
        self.assertTrue(result["evaluation"])
        json.dumps(result,allow_nan=False)
    def test_read_only_and_unknown_escalation(self):
        result=solution.run_incident("INC-101")
        self.assertFalse(result["changes_executed"])
        self.assertEqual(3,len(result["trace"]))
        self.assertEqual("awaiting_human_approval",result["state"])
        self.assertEqual("human_review",solution.run_incident("UNKNOWN")["state"])
        with self.assertRaises(ValueError): solution.call_tool("restart_server","INC-101")
    def test_agent_blocks_invented_tool(self):
        with patch("incident_agent.local_llm_json",return_value={"tool":"restart_server"}):
            result=solution.run_incident("INC-101",True)
            self.assertEqual("human_review",result["state"])
            self.assertFalse(result["changes_executed"])

if __name__=="__main__": unittest.main()
