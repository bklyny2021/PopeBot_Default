#!/usr/bin/env python3
"""
API Server - HTTP interface for creating jobs
Based on Popebot architecture
"""

from flask import Flask, request, jsonify
import os
import uuid
from datetime import datetime
from pathlib import Path

app = Flask(__name__)

# Get API key from environment
API_KEY = os.environ.get('AGENT_API_KEY', 'dev-key-change-in-production')


def require_auth():
    """Check API key authentication"""
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer '):
        return False
    token = auth_header.split('Bearer ')[-1].strip()
    return token == API_KEY


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'timestamp': datetime.now().isoformat()})


@app.route('/job', methods=['POST'])
def create_job():
    """Create a new job"""
    if not require_auth():
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.get_json()
    
    if not data or 'task' not in data:
        return jsonify({'error': 'Task required'}), 400
    
    # Generate job ID
    job_id = f"job-{datetime.now().strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:8]}"
    
    # Create job file
    jobs_dir = Path('jobs')
    jobs_dir.mkdir(exist_ok=True)
    
    job_data = {
        'job_id': job_id,
        'task': data['task'],
        'user_id': data.get('user_id', 'api'),
        'status': 'pending',
        'created_at': datetime.now().isoformat(),
        'requires_approval': data.get('require_approval', True)
    }
    
    import json
    job_file = jobs_dir / f"{job_id}.json"
    with open(job_file, 'w') as f:
        json.dump(job_data, f, indent=2)
    
    return jsonify({
        'status': 'created',
        'job_id': job_id,
        'message': 'Job created. Approve to execute.'
    })


@app.route('/job/<job_id>/status', methods=['GET'])
def get_job_status(job_id):
    """Get job status"""
    if not require_auth():
        return jsonify({'error': 'Unauthorized'}), 401
    
    import json
    job_file = Path('jobs') / f"{job_id}.json"
    
    if not job_file.exists():
        return jsonify({'error': 'Job not found'}), 404
    
    with open(job_file) as f:
        job_data = json.load(f)
    
    return jsonify(job_data)


if __name__ == '__main__':
    print("🚀 Starting PopeBot API Server")
    print("📡 Listening on http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=False)
