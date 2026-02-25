import os
import tweepy
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_x_connection():
    print("Testing X API connection...")
    
    api_key = os.getenv("X_API_KEY")
    api_secret = os.getenv("X_API_KEY_SECRET")
    access_token = os.getenv("X_ACCESS_TOKEN")
    access_token_secret = os.getenv("X_ACCESS_TOKEN_SECRET")
    
    if not all([api_key, api_secret, access_token, access_token_secret]):
        print("❌ Error: Missing X API credentials in .env")
        return False
        
    try:
        # Authenticate with v2 API
        client = tweepy.Client(
            consumer_key=api_key, 
            consumer_secret=api_secret,
            access_token=access_token, 
            access_token_secret=access_token_secret
        )
        
        # Test authentication by getting the authenticated user
        user = client.get_me()
        print(f"✅ Successfully connected to X API as @{user.data.username}")
        return True
    except Exception as e:
        print(f"❌ Failed to connect to X API: {str(e)}")
        return False

if __name__ == "__main__":
    test_x_connection()
