#!/usr/bin/env python3
"""Unit tests for the agent"""

import unittest
import sys
from pathlib import Path

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'agent'))

from planner import TaskPlanner


class TestPlanner(unittest.TestCase):
    def setUp(self):
        self.planner = TaskPlanner()
    
    def test_create_plan(self):
        plan = self.planner.create_plan("Test task", "job-123")
        self.assertEqual(plan['task'], "Test task")
        self.assertEqual(plan['job_id'], "job-123")
        self.assertIn('steps', plan)
        self.assertGreater(len(plan['steps']), 0)


if __name__ == '__main__':
    unittest.main()
