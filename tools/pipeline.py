import os
import sys
from dotenv import load_dotenv

load_dotenv()

# Ensure we're in the project root
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.ig_scraper import scrape_unposted_video
from tools.state_manager import mark_as_posted
from tools.x_poster import post_to_x

def execute_pipeline(instagram_username):
    """
    Rounds up tools and executes business logic deterministically.
    """
    print(f"\n🚀 Starting B.L.A.S.T. Delivery Pipeline for @{instagram_username}")
    print("-" * 50)
    
    # 1. Scrape Unposted Video
    post_data = scrape_unposted_video(instagram_username)
    if not post_data:
        print("❌ Pipeline terminated at Scrape phase. (No new videos found or rate limited)")
        return True # Graceful exit, not an error for cron
        
    post_id = post_data["post_id"]
    
    # 2. Publish to X
    print("\nPublishing to X...")
    tweet_id = post_to_x(post_data["caption"], post_data["local_path"])
    
    if tweet_id:
        print("\nUpdating State...")
        mark_as_posted(post_id)
        
        # Cleanup temp file
        print("Cleaning up .tmp...")
        if os.path.exists(post_data["local_path"]):
            os.remove(post_data["local_path"])
            
        print(f"\n✅ Pipeline Complete. Successfully synced {post_id} to X.")
        return True
    else:
        print("\n❌ Pipeline failed at Publishing phase.")
        # Cleanup temp on failure to save space
        if os.path.exists(post_data["local_path"]):
            os.remove(post_data["local_path"])
        return False

if __name__ == "__main__":
    # The source of truth username is loaded from .env
    TARGET_ACCOUNT = os.getenv("INSTAGRAM_USERNAME")
    
    if not TARGET_ACCOUNT:
        print("❌ Error: INSTAGRAM_USERNAME not found in .env")
        sys.exit(1)
        
    execute_pipeline(TARGET_ACCOUNT)
