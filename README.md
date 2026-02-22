# 🤖 PopeBot - Autonomous AI Agent

Based on Popebot architecture - a secure, self-improving autonomous agent using GitHub Actions.

## ⚠️ Prerequisites

- **GitHub account**
- **GitHub Token** with repo scope
- **Ollama** (for local) OR **API key** (Claude/OpenAI)
- **Python 3.11+**

## 🚀 Quick Start

### 1. Fork/Use This Template

1. Click **"Use this template"** on GitHub
2. Create your repository

### 2. Configure Secrets

Go to `Settings → Secrets and variables → Actions` and add:

| Secret | Required | Description |
|--------|----------|-------------|
| `GITHUB_TOKEN` | ✅ Yes | Your GitHub personal access token |
| `AGENT_API_KEY` | ✅ Yes | Random string for API security |
| `WEBHOOK_SECRET` | ✅ Yes | Random string for webhook security |
| `OLLAMA_URL` | ⚠️ If using Ollama | Your Ollama URL (or ngrok URL) |
| `OLLAMA_MODEL` | ❌ No | Model name (default: llama3.2) |

### 3. Install Locally

```bash
pip install -r requirements.txt
python scripts/setup.py
```

### 4. Start Services

```bash
# Terminal 1: API Server
python api_server.py

# Terminal 2: Telegram Handler (optional)
python telegram_handler.py
```

## 📁 Repository Structure

```
├── agent/
│   ├── job_runner.py       # Job execution
│   ├── planner.py          # Creates plans
│   ├── self_analyzer.py    # Self-improvement
│   └── config/
│       └── agent_config.json
├── jobs/                    # Job storage
│   ├── logs/               # Execution logs
│   └── [job-id].json       # Job metadata
├── tools/                   # Generated tools
├── docs/                    # Generated docs
├── api_server.py           # HTTP API (port 5000)
├── telegram_handler.py     # Telegram webhook
└── .github/workflows/      # GitHub Actions
```

## 💬 Usage

### Via Telegram (Optional)
1. Create Telegram bot via @BotFather
2. Add `TELEGRAM_BOT_TOKEN` secret
3. Set webhook URL
4. Message your bot with tasks

### Via API
```bash
curl -X POST http://localhost:5000/job \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{"task": "Create a Python script"}'
```

### Via GitHub Issues
1. Create issue with task
2. Label it "agent-task"
3. GitHub Actions runs the job
4. Results appear as PR

## 🔐 Security Model

Based on Popebot architecture:
- ✅ Secrets in GitHub Secrets (not repo)
- ✅ PR-based changes (review before merge)
- ✅ Path restrictions (only modify allowed dirs)
- ✅ API key authentication
- ✅ Webhook signature verification

## 📊 Self-Improvement

Run the analyzer to learn from past jobs:

```bash
python agent/self_analyzer.py
```

## 📝 License

MIT - See LICENSE file

## Credits

Architecture based on ["I Built My Own Clawdbot"](https://www.youtube.com/watch?v=zeJ4whgLELE) by Stephen G. Pope
