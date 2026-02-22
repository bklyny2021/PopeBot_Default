#!/usr/bin/env python3
"""
Local entry point for testing
"""

import os
import sys
from pathlib import Path

# Set environment variables for local testing
os.environ.setdefault('JOB_ID', f"local-test-{__import__('datetime').datetime.now().strftime('%Y%m%d%H%M%S')}")
os.environ.setdefault('TASK', 'Test job runner locally')
os.environ.setdefault('USER_ID', 'local')

# Import and run job runner
sys.path.insert(0, str(Path(__file__).parent / 'agent'))

from job_runner import JobRunner

if __name__ == '__main__':
    print("🚀 Running local job test...")
    runner = JobRunner()
    result = runner.run()
    sys.exit(result)
