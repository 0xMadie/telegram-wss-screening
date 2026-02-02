---
name: telegram-wss-screening
description: "Screen and monitor Telegram messages via WebSocket/Webhooks and deliver alerts to a specific channel. Use when you need to watch Telegram groups/channels for specific keywords or patterns and forward them."
---

# Telegram WSS Screening

This skill allows OpenClaw to monitor Telegram traffic in real-time and forward high-signal messages to a target channel based on screening rules.

## Setup

1. **Configure Rules**: Define keywords, regex patterns, or logic in `rules.json`.
2. **Target Channel**: Specify the Telegram `chatId` or `channelId` where alerts should be delivered.
3. **Run Monitor**: Use the provided scripts to start the background screening process.

## Usage

### Start Screening
```bash
./scripts/start_monitor.sh
```

### Add a Rule
Add a new keyword to the screening list:
```bash
./scripts/add_rule.sh "keyword"
```

## Reference
See [references/architecture.md](references/architecture.md) for how the WebSocket connection and message filtering logic works.
