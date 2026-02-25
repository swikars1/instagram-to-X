# SOP: Instagram Public Scraping

## Goal
Fetch an unposted video from a public Instagram account. Iterate through the profile's posts until a video is found that isn't in our `posted_history.json`.

## Inputs
- `username` (string): The Instagram handle to scrape.

## Outputs
- `post_data` (dict):
  ```json
  {
    "post_id": "shortcode",
    "caption": "Full text of the post",
    "media_url": "URL to the raw video/image file",
    "media_type": "VIDEO or IMAGE",
    "timestamp": "ISO-8601"
  }
  ```

## Tool Logic (`tools/ig_scraper.py`)
1. Initialize `instaloader.Instaloader()` with minimal settings.
2. Fetch `Profile.from_username()`.
3. Iterate through `profile.get_posts()`.
4. For each post:
   - Check if `is_video` is True. (User explicitly asked to post videos/reels).
   - Check against `state_manager.is_post_new(post.shortcode)`.
   - If both are True, extract data and download the media to `.tmp/`.
5. Break loop and return the single extracted post data.

## Edge Cases & Handlers
- **No New Videos:** If loop finishes and all videos are already posted, return `None` and exit gracefully.
- **Rate Limit (429):** Instaloader will throw `ConnectionException`. Catch, abort, and wait for the next Cron trigger.
