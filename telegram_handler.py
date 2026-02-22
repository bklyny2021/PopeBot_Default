#!/usr/bin/env python3
"""
Telegram Handler - Webhook for Telegram bot
Based on Popebot architecture
"""

from flask import Flask, request, jsonify
import os
import requests
from pathlib import Path

app = Flask(__name__)

# Configuration
TELEGRAM_BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', '')
AGENT_API_URL = os.environ.get('AGENT_API_URL', 'http://localhost:5000')
AGENT_API_KEY = os.environ.get('AGENT_API_KEY', '')


def send_telegram_message(chat_id, text):
    """Send message to Telegram"""
    if not TELEGRAM_BOT_TOKEN:
        return False
    
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        'chat_id': chat_id,
        'text': text,
        'parse_mode': 'Markdown'
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        return response.ok
    except Exception as e:
        print(f"Failed to send message: {e}")
        return False


def send_typing(chat_id):
    """Send typing indicator"""
    if not TELEGRAM_BOT_TOKEN:
        return
    
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendChatAction"
    try:
        requests.post(url, json={'chat_id': chat_id, 'action': 'typing'}, timeout=5)
    except:
        pass


@app.route('/webhook', methods=['POST'])
def webhook():
    """Handle incoming Telegram messages"""
    data = request.get_json()
    
    if not data or 'message' not in data:
        return jsonify({'ok': True})
    
    message = data['message']
    chat_id = message.get('chat', {}).get('id')
    text = message.get('text', '')
    user_id = message.get('from', {}).get('id')
    
    if not chat_id or not text:
        return jsonify({'ok': True})
    
    # Acknowledge receipt
    send_telegram_message(chat_id, "👍")
    
    # Show typing
    send_typing(chat_id)
    
    # Handle approval responses
    if text.lower() in ['yes', 'approve', 'ok', 'go']:
        send_telegram_message(chat_id, "✅ Approval received! Executing job...")
        return jsonify({'ok': True})
    
    # Create job via API
    try:
        response = requests.post(
            f"{AGENT_API_URL}/job",
            headers={'Authorization': f'Bearer {AGENT_API_KEY}'},
            json={
                'task': text,
                'user_id': str(user_id),
                'source': 'telegram'
            },
            timeout=30
        )
        
        if response.ok:
            result = response.json()
            reply = f"""📋 *New Job Created*

🆔 Job ID: `{result.get('job_id')}`
📝 Task: {text[:100]}...

⚠️ This job requires your approval.
Reply *yes* to execute or *cancel* to abort.
"""
            send_telegram_message(chat_id, reply)
        else:
            send_telegram_message(chat_id, "❌ Failed to create job. Please try again.")
            
    except Exception as e:
        print(f"Error creating job: {e}")
        send_telegram_message(chat_id, "❌ Error connecting to agent. Please try again later.")
    
    return jsonify({'ok': True})


if __name__ == '__main__':
    print("🤖 Starting PopeBot Telegram Handler")
    print("📡 Listening on http://localhost:5001")
    app.run(host='0.0.0.0', port=5001, debug=False)
