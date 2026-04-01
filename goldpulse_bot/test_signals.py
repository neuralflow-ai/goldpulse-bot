#!/usr/bin/env python3
"""
GoldPulse AI — Test Script
Sends dummy versions of all signal types to Telegram to verify formatting.
"""

import os
import requests
from datetime import datetime
import pytz

TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
PKT = pytz.timezone("Asia/Karachi")


def get_chat_id() -> str | None:
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/getUpdates"
    r = requests.get(url, timeout=10)
    data = r.json()
    for update in reversed(data.get("result", [])):
        msg = update.get("message") or update.get("channel_post")
        if msg:
            return str(msg["chat"]["id"])
    return None


def send(message: str, chat_id: str):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    r = requests.post(url, json={
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML"
    }, timeout=10)
    if r.status_code == 200:
        print("✅ Sent!")
    else:
        print(f"❌ Failed: {r.text}")


def test_morning_brief(chat_id: str):
    now_pkt = datetime.now(PKT)
    msg = (
        f"🌅 <b>GOLDPULSE AI — MORNING BRIEF</b> <i>[TEST]</i>\n"
        f"📅 {now_pkt.strftime('%A, %d %B %Y')} | PKT {now_pkt.strftime('%I:%M %p')}\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🟢 <b>DAILY BIAS: BULLISH</b>\n"
        f"📝 Higher Highs + Higher Lows forming\n\n"
        f"💰 <b>Current Gold:</b> $3,118.50\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🌏 <b>ASIA RANGE:</b>\n"
        f"   🔺 High: $3,124.80\n"
        f"   🔻 Low:  $3,109.20\n"
        f"   📏 Range: 156.0 pips\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🎯 <b>WATCH TODAY:</b>\n"
        f"🟢 Look for SELL of Asia HIGH → Then BUY opportunity\n\n"
        f"⏰ <b>Key Sessions (PKT):</b>\n"
        f"   🇬🇧 London Open: 2:00 PM\n"
        f"   🇺🇸 NY Open: 7:00 PM\n"
        f"   ⚡ Best setup window: 2 PM - 4 PM\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"⚠️ <i>Educational analysis only. Not financial advice.</i>"
    )
    print("📤 Sending TEST Morning Brief...")
    send(msg, chat_id)


def test_bullish_sweep_alert(chat_id: str):
    now_pkt = datetime.now(PKT)
    msg = (
        f"🚨 <b>GOLDPULSE — SMC SETUP ALERT!</b> <i>[TEST]</i>\n"
        f"⏰ {now_pkt.strftime('%I:%M %p PKT')}\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🎯 <b>BULLISH SWEEP</b>\n"
        f"🟢 Daily Bias: BULLISH\n\n"
        f"💰 <b>Current Price:</b> $3,110.20\n"
        f"📍 <b>Swept Level:</b> $3,109.20\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"📊 <b>FAIR VALUE GAP:</b>\n"
        f"   Zone: $3,108.50 - $3,111.80\n"
        f"   Mid:  $3,110.15\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🎯 <b>TRADE SETUP: 🟢 BUY</b>\n"
        f"   Entry:  $3,110.15\n"
        f"   SL:     $3,102.15 (8.0 pips)\n"
        f"   TP1:    $3,126.15 (1:2 RR)\n"
        f"   TP2:    $3,134.15 (1:3 RR)\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🤖 <b>AI ANALYSIS:</b>\n"
        f"Price swept the Asia Low in a bullish structure, triggering a classic SMC liquidity grab. "
        f"A Bullish FVG formed just above the swept level — ideal for a long entry on retest. "
        f"Key risk: break below $3,105. Confidence: High.\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"✅ <b>CONFIRM ON CHART</b> before entering!\n"
        f"Open TradingView → Check FVG on 15M → Verify setup\n\n"
        f"⚠️ <i>Risk max 1-2% per trade. Educational only.</i>"
    )
    print("📤 Sending TEST Bullish Sweep Alert...")
    send(msg, chat_id)


def test_bearish_sweep_alert(chat_id: str):
    now_pkt = datetime.now(PKT)
    msg = (
        f"🚨 <b>GOLDPULSE — SMC SETUP ALERT!</b> <i>[TEST]</i>\n"
        f"⏰ {now_pkt.strftime('%I:%M %p PKT')}\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🎯 <b>BEARISH SWEEP</b>\n"
        f"🔴 Daily Bias: BEARISH\n\n"
        f"💰 <b>Current Price:</b> $3,123.90\n"
        f"📍 <b>Swept Level:</b> $3,124.80\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"📊 <b>FAIR VALUE GAP:</b>\n"
        f"   Zone: $3,121.40 - $3,125.00\n"
        f"   Mid:  $3,123.20\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🎯 <b>TRADE SETUP: 🔴 SELL</b>\n"
        f"   Entry:  $3,123.20\n"
        f"   SL:     $3,131.20 (8.0 pips)\n"
        f"   TP1:    $3,107.20 (1:2 RR)\n"
        f"   TP2:    $3,099.20 (1:3 RR)\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🤖 <b>AI ANALYSIS:</b>\n"
        f"Bearish structure confirmed as price grabbed Asia High liquidity. "
        f"A Bearish FVG sits just below the sweep zone — strong sell opportunity on retest. "
        f"Key risk: close above $3,128. Confidence: Medium.\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"✅ <b>CONFIRM ON CHART</b> before entering!\n"
        f"Open TradingView → Check FVG on 15M → Verify setup\n\n"
        f"⚠️ <i>Risk max 1-2% per trade. Educational only.</i>"
    )
    print("📤 Sending TEST Bearish Sweep Alert...")
    send(msg, chat_id)


def test_no_setup(chat_id: str):
    now_pkt = datetime.now(PKT)
    msg = (
        f"⏳ <b>GOLDPULSE — MARKET SCAN</b> <i>[TEST]</i>\n"
        f"⏰ {now_pkt.strftime('%I:%M %p PKT')}\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"⚪ <b>DAILY BIAS: NEUTRAL</b>\n"
        f"📝 No clear structure — wait for confirmation\n\n"
        f"💰 <b>Current Gold:</b> $3,116.40\n\n"
        f"🌏 <b>Asia Range:</b>\n"
        f"   🔺 High: $3,121.00\n"
        f"   🔻 Low:  $3,111.00\n\n"
        f"🔍 <b>Status:</b> No sweep detected yet.\n"
        f"Price is ranging inside the Asia range.\n"
        f"Waiting for a clean liquidity grab...\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"⚠️ <i>No trade — wait for setup. Educational only.</i>"
    )
    print("📤 Sending TEST No Setup (Neutral) message...")
    send(msg, chat_id)


if __name__ == "__main__":
    print("=" * 50)
    print("🧪 GoldPulse AI — Test Mode")
    print("=" * 50)

    chat_id = get_chat_id()
    if not chat_id:
        print("❌ Could not get chat ID. Send /start to your bot first.")
        exit(1)

    print(f"✅ Chat ID: {chat_id}\n")

    test_morning_brief(chat_id)
    import time; time.sleep(2)

    test_bullish_sweep_alert(chat_id)
    time.sleep(2)

    test_bearish_sweep_alert(chat_id)
    time.sleep(2)

    test_no_setup(chat_id)

    print("\n✅ All test signals sent! Check your Telegram.")
