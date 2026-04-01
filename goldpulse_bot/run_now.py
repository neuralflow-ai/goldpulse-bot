#!/usr/bin/env python3
"""
GoldPulse AI — Run Now
Immediately fires the morning brief AND a sweep check with live data.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from bot import (
    auto_get_chat_id,
    send_morning_brief,
    check_and_alert_sweep,
    get_gold_data,
    get_daily_bias,
    get_asia_range,
    detect_sweep,
    send_telegram,
    PKT
)
from datetime import datetime

if __name__ == "__main__":
    print("=" * 50)
    print("⚡ GoldPulse AI — Live Signal Run")
    print("=" * 50)

    chat_id = auto_get_chat_id()
    if not chat_id:
        print("❌ Could not get chat ID.")
        exit(1)

    print(f"✅ Chat ID: {chat_id}\n")

    print("📊 Fetching live gold data & sending Morning Brief...")
    send_morning_brief(chat_id)

    print("\n🔍 Running live sweep check...")
    check_and_alert_sweep(chat_id)

    print("\n✅ Done! Check your Telegram for live signals.")
