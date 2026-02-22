#!/usr/bin/env python3
"""
Setup script - Automated configuration
Based on Popebot npm run setup
"""

import os
import sys
import subprocess
from pathlib import Path


def check_prerequisites():
    """Check required tools are installed"""
    print("🔍 Checking prerequisites...")
    
    checks = [
        ("python3", "Python 3"),
        ("git", "Git"),
    ]
    
    all_good = True
    for cmd, name in checks:
        result = subprocess.run(
            ["which", cmd],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print(f"  ✅ {name}")
        else:
            print(f"  ❌ {name} - Not installed")
            all_good = False
    
    return all_good


def setup_directories():
    """Create required directories"""
    print("\n📁 Creating directories...")
    
    dirs = [
        "jobs/logs",
        "tools",
        "docs", 
        "scripts",
        "tests",
    ]
    
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)
        print(f"  ✅ {d}")


def install_python_deps():
    """Install Python dependencies"""
    print("\n📦 Installing Python dependencies...")
    
    subprocess.run([
        sys.executable, "-m", "pip", "install", "-r", "agent/requirements.txt"
    ], check=False)


def create_env_template():
    """Create .env template"""
    print("\n📝 Creating .env template...")
    
    if Path(".env").exists():
        print("  ⚠️ .env already exists, skipping")
        return
    
    env_content = """# GitHub Configuration
GITHUB_TOKEN=your_github_token_here
GITHUB_REPO=your_username/popebot

# API Security (generate random strings)
AGENT_API_KEY=your-secret-api-key
WEBHOOK_SECRET=your-webhook-secret

# Telegram (optional)
TELEGRAM_BOT_TOKEN=your_bot_token

# Ollama Configuration (if using local models)
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
"""
    
    with open(".env", "w") as f:
        f.write(env_content)
    
    print("  ✅ Created .env template")
    print("  ⚠️  Edit .env and add your credentials!")


def main():
    """Main setup"""
    print("🚀 PopeBot Setup")
    print("=" * 50)
    
    # Check prerequisites
    if not check_prerequisites():
        print("\n❌ Missing prerequisites. Please install them first.")
        return 1
    
    # Setup
    setup_directories()
    install_python_deps()
    create_env_template()
    
    print("\n" + "=" * 50)
    print("✅ Setup complete!")
    print("\nNext steps:")
    print("1. Edit .env file with your credentials")
    print("2. Set up GitHub Secrets (see README.md)")
    print("3. Start API: python api_server.py")
    print("4. Start Telegram: python telegram_handler.py")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
