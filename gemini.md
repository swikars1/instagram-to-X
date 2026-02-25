# 🧠 Project Constitution — gemini.md

> This file is **law**. All schemas, rules, and architectural invariants live here.

---

## Status: 🟢 Project Complete

B.L.A.S.T. pipeline successfully implemented and structurally verified. Ready for deployment.

---

## Data Schema

### 1. Source Data (Instagram Post)
The raw data fetched from the public Instagram account.
```json
{
  "post_id": "string (unique identifier)",
  "shortcode": "string",
  "caption": "string",
  "media_url": "string (URL to video/image)",
  "media_type": "string (e.g., 'VIDEO', 'IMAGE')",
  "timestamp": "ISO-8601 string"
}
```

### 2. State Tracking (Local DB: `.tmp/posted_history.json`)
Used to ensure we never post the same reel twice, and to track the last checked position if crawling chronologically.
```json
{
  "posted_ids": ["string (post_id)"],
  "last_crawled_timestamp": "ISO-8601 string (optional)"
}
```

### 3. Delivery Payload (X API)
The final payload sent to the external services.
```json
{
  "x_payload": {
    "text": "string (caption tailored for X)",
    "media_urls": ["string (local paths to downloaded media)"]
  }
}
```

---

## Behavioral Rules

1. **Anti-Duplication:** Never post the same reel/post twice. Must check `.tmp/posted_history.json` before processing.
2. **Frequency:** System is expected to run 3x per day (Cron/Trigger logic). Each run processes exactly 1 video.
3. **Historical Sync:** Instead of only grabbing the absolute newest post, the scraper should find the most recent/relevant post that *has not* been posted yet, allowing gradual synchronization of an entire back catalog of videos.
4. **Delivery Requirement:** Must successfully post to X.

---

## Architectural Invariants

1. No code in `tools/` until Discovery is complete and schema is confirmed.
2. All intermediate files live in `.tmp/`.
3. All API keys/secrets live in `.env`.
4. SOPs in `architecture/` are updated **before** code changes.
5. `gemini.md` is updated only when schemas change, rules are added, or architecture is modified.

---

## Maintenance Log

| Date | Change | Author |
|------|--------|--------|
| 2026-02-25 | Protocol 0: Project initialized | System Pilot |
| 2026-02-25 | Phase 1: Added Data Schema and Behavioral Rules | System Pilot |
| 2026-02-25 | Phase 2: Blueprint approved, started Link phase | System Pilot |
| 2026-02-25 | Phase 2: Removed Email requirement per user request | System Pilot |
| 2026-02-25 | Phase 3-5: Completed 3-Layer Build, Pipeline, and Triggers | System Pilot |
