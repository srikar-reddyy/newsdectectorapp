#!/usr/bin/env python3
"""
Test script to verify API keys are working
"""
import os
from dotenv import load_dotenv
import google.generativeai as genai
from googleapiclient.discovery import build

# Load environment variables
load_dotenv('.env')
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GOOGLE_CSE_ID = os.getenv("GOOGLE_CSE_ID")

def test_gemini():
    """Test Gemini API"""
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel(model_name="gemini-2.0-flash")
        response = model.generate_content("Hello, this is a test. Please respond with 'Gemini API working!'")
        print("Gemini API: WORKING")
        print(f"Response: {response.text}")
        return True
    except Exception as e:
        print(f"Gemini API: FAILED - {e}")
        return False

def test_google_search():
    """Test Google Custom Search API"""
    try:
        service = build("customsearch", "v1", developerKey=GOOGLE_API_KEY)
        result = service.cse().list(
            q="test search",
            cx=GOOGLE_CSE_ID,
            num=1
        ).execute()
        print("Google Search API: WORKING")
        if 'items' in result:
            print(f"Found {len(result['items'])} results")
        return True
    except Exception as e:
        print(f"Google Search API: FAILED - {e}")
        return False

if __name__ == "__main__":
    print("Testing API Keys...\n")
    
    gemini_ok = test_gemini()
    print()
    search_ok = test_google_search()
    
    print(f"\nResults:")
    print(f"Gemini API: {'OK' if gemini_ok else 'FAILED'}")
    print(f"Google Search API: {'OK' if search_ok else 'FAILED'}")
    
    if gemini_ok and search_ok:
        print("\nAll APIs are working! You just need a valid Telegram bot token.")
    else:
        print("\nSome APIs need attention.")