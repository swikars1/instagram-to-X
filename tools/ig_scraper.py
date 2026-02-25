import instaloader
import os
import sys
import requests

# Ensure we're in the project root so `tools.state_manager` works when running directly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.state_manager import is_post_new

def scrape_unposted_video(username):
    """
    Scrapes the most recent unposted video from a public Instagram account.
    Iterates through posts until it finds a video that isn't in posted_history.json.
    Downloads the media to .tmp/ and returns post metadata.
    """
    print(f"Fetching posts for @{username} to find an unposted video...")
    
    loader = instaloader.Instaloader(
        download_pictures=False,
        download_video_thumbnails=False,
        download_geotags=False,
        download_comments=False,
        save_metadata=False,
        compress_json=False
    )
    
    try:
        profile = instaloader.Profile.from_username(loader.context, username)
        
        for post in profile.get_posts():
            # Only process videos
            if not post.is_video:
                continue
                
            post_id = post.shortcode
            
            # Check if we have already posted it
            if not is_post_new(post_id):
                continue
                
            # X limits videos to 140s (or 120s as per the API error message).
            duration = getattr(post, 'video_duration', 0)
            if duration and duration > 120:
                print(f"⏭️ Skipping video {post_id} because it is too long ({duration}s).")
                from tools.state_manager import mark_as_posted
                mark_as_posted(post_id) # Mark so we don't evaluate it again
                continue
                
            print(f"✨ Found unposted video: {post_id}")
            
            caption = post.caption if post.caption else ""
            media_url = post.video_url
            timestamp = post.date_utc.isoformat()
            
            # Download Media to .tmp/
            os.makedirs(".tmp", exist_ok=True)
            local_filename = f".tmp/{post_id}.mp4"
            
            print(f"Downloading media to {local_filename}...")
            response = requests.get(media_url, stream=True)
            if response.status_code == 200:
                with open(local_filename, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                print("✅ Download successful.")
                
                return {
                    "post_id": post_id,
                    "caption": caption,
                    "media_url": media_url,
                    "local_path": local_filename,
                    "media_type": "VIDEO",
                    "timestamp": timestamp
                }
            else:
                print(f"❌ Failed to download media. HTTP Status: {response.status_code}")
                # Try the next video if this download failed? Let's just return None for safety and retry next cron.
                return None
                
        print("⏭️ No unposted videos found for this account.")
        return None
        
    except Exception as e:
        print(f"❌ Scraper error: {str(e)}")
        return None

if __name__ == "__main__":
    # Test script with the user's source of truth
    data = scrape_unposted_video("instagram")
    if data:
        print(f"Test scrape found: {data['post_id']}")
    else:
        print("No unposted videos found.")
