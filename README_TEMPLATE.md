# 🤖 Your PopeBot Instance

This is your personal autonomous AI agent.

## 🔧 Configuration Required

### 1. GitHub Secrets
Add these secrets in `Settings → Secrets → Actions`:

- `GITHUB_TOKEN` - Your GitHub personal access token
- `AGENT_API_KEY` - Random string for API security
- `WEBHOOK_SECRET` - Random string for webhooks
- `TELEGRAM_BOT_TOKEN` (optional) - For Telegram integration

### 2. Environment Setup
```bash
python scripts/setup.py
```

### 3. Start Services
```bash
# API Server
python api_server.py

# Telegram Handler (optional)
python telegram_handler.py
```

## 📖 Documentation
See the original template for full documentation.
