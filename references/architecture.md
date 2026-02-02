# Architecture: Telegram WSS Screening

The screening process uses a WebSocket connection (or MTProto listener via Lia persona) to ingest messages.

## Filtering Logic
1. **Ingest**: Listen to all configured groups/channels.
2. **Filter**: Match message text against `rules.json`.
3. **Deduplicate**: Ensure the same signal isn't sent multiple times within a short window.
4. **Deliver**: Forward the matched message + context (group name, sender) to the target delivery channel.

## MTProto Integration
For private groups or deep monitoring, this skill integrates with the `Lia` persona's MTProto session to scrape messages that aren't available via standard Bot API webhooks.
