#!/usr/bin/env python3
"""
Self-Improvement Analyzer
Analyzes past job logs to suggest improvements
Based on Popebot architecture
"""

import json
from pathlib import Path
from collections import Counter


class SelfAnalyzer:
    def __init__(self):
        self.logs_dir = Path(__file__).parent.parent / "jobs" / "logs"
        
    def load_logs(self):
        logs = []
        for log_file in self.logs_dir.glob("*.log.json"):
            try:
                with open(log_file) as f:
                    logs.append(json.load(f))
            except:
                pass
        return logs
    
    def analyze(self, logs):
        if not logs:
            return {"error": "No logs found"}
        
        total = len(logs)
        success = sum(1 for l in logs if isinstance(l, list) and any('completed' in str(entry.get('message', '')) for entry in l))
        
        # Error analysis
        error_counts = Counter()
        for log in logs:
            if isinstance(log, list):
                for entry in log:
                    if entry.get('level') == 'ERROR':
                        error_counts['errors'] += 1
        
        analysis = {
            "total_jobs": total,
            "error_count": dict(error_counts),
            "notes": "Run this periodically to identify patterns and improvements"
        }
        
        return analysis
    
    def print_report(self, analysis):
        print("\n" + "="*50)
        print("🧠 SELF-IMPROVEMENT ANALYSIS")
        print("="*50)
        
        print(f"\n📊 Job Statistics:")
        print(f"  Total Jobs: {analysis.get('total_jobs', 0)}")
        
        if analysis.get('error_count'):
            print(f"\n⚠️  Errors Found:")
            for key, count in analysis['error_count'].items():
                print(f"  {key}: {count}")
        
        print("\n" + "="*50)


def main():
    analyzer = SelfAnalyzer()
    logs = analyzer.load_logs()
    analysis = analyzer.analyze(logs)
    analyzer.print_report(analysis)


if __name__ == '__main__':
    main()
