#!/usr/bin/env python3
"""
Cloud Monitoring Script - Runs on Render.com 24/7
"""
import requests
import time
import os
from datetime import datetime
from pymongo import MongoClient
from typing import Dict, Any

# Get configuration from environment variables
SLACK_WEBHOOK_URL = os.getenv('SLACK_WEBHOOK_URL')
SERVER_URL = os.getenv('SERVER_URL')
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
DB_NAME = "monitoring"
CHECK_INTERVAL = 30

class ServerMonitor:
    # ... (same code as monitor.py)
    # Just copy the entire ServerMonitor class

if __name__ == "__main__":
    # Verify environment variables
    if not SLACK_WEBHOOK_URL:
        print("❌ Error: SLACK_WEBHOOK_URL not set!")
        exit(1)
    if not SERVER_URL:
        print("❌ Error: SERVER_URL not set!")
        exit(1)
    
    print(f"🚀 Starting cloud monitor...")
    print(f"📊 Monitoring: {SERVER_URL}")
    print(f"📢 Slack webhook configured: ✅")
    print(f"💾 MongoDB: {MONGO_URI}")
    
    monitor = ServerMonitor()
    monitor.run()