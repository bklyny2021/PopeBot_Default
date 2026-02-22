#!/usr/bin/env python3
"""
Job Runner - Executes autonomous agent tasks
Based on Popebot architecture
"""

import os
import json
import sys
from pathlib import Path
from datetime import datetime


class JobRunner:
    def __init__(self):
        self.job_id = os.environ.get('JOB_ID', f"job-{datetime.now().strftime('%Y%m%d%H%M%S')}")
        self.task = os.environ.get('TASK', 'No task provided')
        self.user_id = os.environ.get('USER_ID', 'github-actions')
        self.jobs_dir = Path('jobs')
        self.logs_dir = self.jobs_dir / 'logs'
        
    def create_job_file(self):
        """Create job metadata file"""
        self.jobs_dir.mkdir(exist_ok=True)
        
        job_data = {
            'job_id': self.job_id,
            'task': self.task,
            'user_id': self.user_id,
            'status': 'running',
            'created_at': datetime.now().isoformat(),
            'plan': {
                'summary': f"Execute: {self.task}",
                'steps': ['Analyze task', 'Create plan', 'Execute steps', 'Save results'],
                'files_expected': []
            }
        }
        
        job_file = self.jobs_dir / f"{self.job_id}.json"
        with open(job_file, 'w') as f:
            json.dump(job_data, f, indent=2)
            
        return job_file
    
    def log_entry(self, level, message):
        """Log an entry to the job log"""
        self.logs_dir.mkdir(exist_ok=True)
        log_file = self.logs_dir / f"{self.job_id}.log.json"
        
        entry = {
            'timestamp': datetime.now().isoformat(),
            'level': level,
            'message': message
        }
        
        # Append to log
        log_data = []
        if log_file.exists():
            with open(log_file) as f:
                log_data = json.load(f)
        
        log_data.append(entry)
        
        with open(log_file, 'w') as f:
            json.dump(log_data, f, indent=2)
    
    def update_job_status(self, status, result=None):
        """Update job status"""
        job_file = self.jobs_dir / f"{self.job_id}.json"
        
        with open(job_file) as f:
            job_data = json.load(f)
        
        job_data['status'] = status
        job_data['updated_at'] = datetime.now().isoformat()
        
        if result:
            job_data['result'] = result
            
        with open(job_file, 'w') as f:
            json.dump(job_data, f, indent=2)
    
    def execute_task(self):
        """Execute the task - override this method"""
        # This is a template - implement your logic here
        self.log_entry('INFO', f'Starting task: {self.task}')
        self.log_entry('INFO', 'Task execution placeholder - customize in job_runner.py')
        
        # Example: Create a placeholder file
        tools_dir = Path('tools')
        tools_dir.mkdir(exist_ok=True)
        
        placeholder = tools_dir / f"{self.job_id}_result.txt"
        with open(placeholder, 'w') as f:
            f.write(f"Job: {self.job_id}\n")
            f.write(f"Task: {self.task}\n")
            f.write(f"Executed at: {datetime.now().isoformat()}\n")
            f.write("\nCustomize job_runner.py to implement actual task execution.\n")
        
        self.log_entry('INFO', f'Created placeholder: {placeholder}')
        
        return {
            'success': True,
            'files_created': [str(placeholder)],
            'message': 'Task executed (placeholder mode)'
        }
    
    def run(self):
        """Main execution flow"""
        print(f"🤖 Job Runner: {self.job_id}")
        print(f"📝 Task: {self.task}")
        
        # Create job file
        job_file = self.create_job_file()
        print(f"📄 Job file: {job_file}")
        
        # Initial log
        self.log_entry('INFO', f'Job created: {self.job_id}')
        self.log_entry('INFO', f'Task: {self.task}')
        
        try:
            # Execute task
            result = self.execute_task()
            
            # Update status
            self.update_job_status('completed', result)
            self.log_entry('INFO', 'Job completed successfully')
            
            print(f"✅ Job completed: {self.job_id}")
            return 0
            
        except Exception as e:
            # Log error
            self.log_entry('ERROR', str(e))
            self.update_job_status('failed', {'error': str(e)})
            
            print(f"❌ Job failed: {e}")
            return 1


if __name__ == '__main__':
    runner = JobRunner()
    sys.exit(runner.run())
