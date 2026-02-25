import os
import tweepy
from dotenv import load_dotenv

load_dotenv()

def post_to_x(caption, local_media_path):
    """
    Uploads media and posts a tweet to X.
    """
    print("Preparing X payload...")
    
    api_key = os.getenv("X_API_KEY")
    api_secret = os.getenv("X_API_KEY_SECRET")
    access_token = os.getenv("X_ACCESS_TOKEN")
    access_token_secret = os.getenv("X_ACCESS_TOKEN_SECRET")
    
    if not all([api_key, api_secret, access_token, access_token_secret]):
        print("❌ Error: Missing X API credentials in .env")
        return False
        
    try:
        # v1.1 API needed for Media Upload
        auth = tweepy.OAuth1UserHandler(
            api_key, api_secret, access_token, access_token_secret
        )
        api = tweepy.API(auth)
        
        # v2 Client needed for Tweet Creation
        client = tweepy.Client(
            consumer_key=api_key, 
            consumer_secret=api_secret,
            access_token=access_token, 
            access_token_secret=access_token_secret
        )
        
        # Format Caption (Truncate if > 280 chars)
        if len(caption) > 280:
            caption = caption[:277] + "..."
            
        # Upload Media
        print(f"Uploading media: {local_media_path}...")
        media = api.media_upload(filename=local_media_path)
        media_id = media.media_id
        print(f"Media uploaded successfully. ID: {media_id}")
        
        # Create Tweet
        print("Publishing tweet...")
        response = client.create_tweet(text=caption, media_ids=[media_id])
        tweet_id = response.data['id']
        
        print(f"✅ Successfully posted to X! Tweet ID: {tweet_id}")
        return tweet_id
        
    except Exception as e:
        print(f"❌ Failed to post to X: {str(e)}")
        return False

if __name__ == "__main__":
    # Safe test note: Do not run this without a valid media path
    print("X Poster initialized.")
