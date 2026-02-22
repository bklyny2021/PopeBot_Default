#!/usr/bin/env python3
"""
Planner - Creates execution plans for tasks
Based on Popebot architecture
"""

import json
from datetime import datetime
from pathlib import Path


class TaskPlanner:
    """Creates detailed execution plans for tasks"""
    
    def create_plan(self, task, job_id):
        """Create a plan for task execution"""
        
        plan = {
            'job_id': job_id,
            'task': task,
            'created_at': datetime.now().isoformat(),
            'summary': self._analyze_task(task),
            'steps': self._create_steps(task),
            'files_expected': self._predict_files(task),
            'approvals_required': True,
            'estimated_duration': '5-10 minutes'
        }
        
        return plan
    
    def _analyze_task(self, task):
        """Analyze what the task requires"""
        task_lower = task.lower()
        
        if 'search' in task_lower or 'find' in task_lower:
            return f"Search task: {task}"
        elif 'create' in task_lower or 'build' in task_lower or 'make' in task_lower:
            return f"Creation task: {task}"
        elif 'analyze' in task_lower or 'check' in task_lower:
            return f"Analysis task: {task}"
        else:
            return f"General task: {task}"
    
    def _create_steps(self, task):
        """Create execution steps"""
        steps = [
            'Understand the task requirements',
            'Research if needed',
            'Create implementation',
            'Save results to appropriate files',
            'Generate summary report'
        ]
        return steps
    
    def _predict_files(self, task):
        """Predict what files will be created"""
        task_lower = task.lower()
        files = []
        
        if 'script' in task_lower or 'code' in task_lower or 'python' in task_lower:
            files.append('tools/generated_script.py')
        
        if 'search' in task_lower or 'report' in task_lower:
            files.append('docs/search_results.md')
            files.append('docs/search_results.json')
        
        if 'doc' in task_lower or 'readme' in task_lower:
            files.append('docs/generated_documentation.md')
        
        # Always add job metadata
        files.append(f'jobs/{{job_id}}.json')
        files.append(f'jobs/logs/{{job_id}}.log.json')
        
        return files
    
    def format_for_display(self, plan):
        """Format plan for human reading"""
        output = []
        output.append("="*60)
        output.append("📋 EXECUTION PLAN")
        output.append("="*60)
        output.append(f"\n📝 Task: {plan['task']}")
        output.append(f"🆔 Job ID: {plan['job_id']}")
        output.append(f"📊 Summary: {plan['summary']}")
        output.append(f"⏱️  Estimated: {plan['estimated_duration']}")
        output.append("\n📌 Steps:")
        
        for i, step in enumerate(plan['steps'], 1):
            output.append(f"  {i}. {step}")
        
        output.append("\n📁 Files that will be created:")
        for file in plan['files_expected']:
            output.append(f"  - {file}")
        
        if plan.get('approvals_required'):
            output.append("\n⚠️  This plan requires your approval before execution.")
            output.append("   Reply with 'yes' or 'approve' to proceed.")
        
        output.append("\n" + "="*60)
        
        return "\n".join(output)


if __name__ == '__main__':
    # Example usage
    import sys
    
    planner = TaskPlanner()
    
    if len(sys.argv) > 1:
        task = sys.argv[1]
    else:
        task = "Create a Python script to calculate fibonacci numbers"
    
    job_id = f"job-{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    plan = planner.create_plan(task, job_id)
    print(planner.format_for_display(plan))
    
    # Save plan
    Path('jobs').mkdir(exist_ok=True)
    with open(f'jobs/{job_id}_plan.json', 'w') as f:
        json.dump(plan, f, indent=2)
    print(f"\n💾 Plan saved to: jobs/{job_id}_plan.json")
