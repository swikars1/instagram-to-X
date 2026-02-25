# SOP: X API Publishing

## Goal
Publish a downloaded media file and caption to X.

## Inputs
- `caption` (string): Text for the tweet.
- `media_path` (string): Local path in `.tmp/` to the downloaded media file.
- `media_type` (string): 'VIDEO' or 'IMAGE'.

## Outputs
- `success` (bool)
- `tweet_id` (string): If successful.

## Tool Logic (`tools/x_poster.py`)
1. Load credentials from `.env`.
2. Initialize Tweepy v1 API (for media upload) and v2 Client (for tweet creation).
    > *Note:* X API v2 requires v1.1 for media uploads.
3. Upload media using `api.media_upload(filename=media_path)`.
4. Create tweet using `client.create_tweet(text=caption, media_ids=[media_id])`.
5. Return Tweet ID.

## Edge Cases & Handlers
- **Caption Too Long:** X limit is 280 chars. Truncate caption and add `...` if it exceeds 280 characters.
- **Media Too Large:** X has a 512MB limit for videos. If file is larger, abort and log.
- **API Rate Limit:** Catch `TweepyException`. Return fail.
