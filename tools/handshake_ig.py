import instaloader

def test_instagram_connection(username="instagram"):
    print(f"Testing Instagram public scraping for account: @{username}...")
    
    try:
        # Initialize Instaloader (no auth required for public profiles initially)
        loader = instaloader.Instaloader(
            download_pictures=False,
            download_video_thumbnails=False,
            download_geotags=False,
            download_comments=False,
            save_metadata=False,
            compress_json=False
        )
        
        # Try fetching the profile
        profile = instaloader.Profile.from_username(loader.context, username)
        
        # Test fetching the latest post
        posts = profile.get_posts()
        latest_post = next(posts)
        
        print(f"✅ Successfully accessed @{profile.username}")
        print(f"   Followers: {profile.followers}")
        print(f"   Latest Post ID: {latest_post.shortcode}")
        print(f"   Latest Post Type: {'Video' if latest_post.is_video else 'Image'}")
        
        return True
    except Exception as e:
        print(f"❌ Failed to scrape Instagram: {str(e)}")
        print("Note: Instagram aggressively blocks unauthenticated scraping. Auth or proxies may be required.")
        return False

if __name__ == "__main__":
    # Test with a known public account (or user's account if they prefer)
    test_instagram_connection("instagram")
