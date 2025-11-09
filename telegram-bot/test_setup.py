#!/usr/bin/env python3
"""
Test script to verify the telegram bot setup and API key configuration.
"""

import os
from dotenv import load_dotenv

def test_env_setup():
    """Test if environment variables are properly configured."""
    print("Testing environment setup...")
    
    # Load environment variables
    load_dotenv('.env')
    
    # Check required API keys
    required_keys = {
        'TELEGRAM_API_KEY': 'Telegram Bot Token',
        'GEMINI_API_KEY': 'Gemini API Key', 
        'GOOGLE_API_KEY': 'Google API Key',
        'GOOGLE_CSE_ID': 'Google Custom Search Engine ID'
    }
    
    missing_keys = []
    placeholder_keys = []
    
    for key, description in required_keys.items():
        value = os.getenv(key)
        if not value:
            missing_keys.append(f"{key} ({description})")
        elif 'your_' in value.lower() or 'here' in value.lower():
            placeholder_keys.append(f"{key} ({description})")
        else:
            print(f"[OK] {key}: Configured")
    
    if missing_keys:
        print(f"\n[ERROR] Missing environment variables:")
        for key in missing_keys:
            print(f"   - {key}")
    
    if placeholder_keys:
        print(f"\n[WARNING] Placeholder values detected (need real API keys):")
        for key in placeholder_keys:
            print(f"   - {key}")
    
    if not missing_keys and not placeholder_keys:
        print("\n[OK] All API keys are configured!")
        return True
    else:
        print(f"\nTo get your API keys:")
        print(f"   1. Telegram Bot Token: https://t.me/BotFather")
        print(f"   2. Gemini API Key: https://aistudio.google.com/app/apikey")
        print(f"   3. Google API Key: https://console.cloud.google.com/apis/credentials")
        print(f"   4. Google CSE ID: https://programmablesearchengine.google.com/controlpanel/create")
        return False

def test_imports():
    """Test if all required packages can be imported."""
    print("\nTesting package imports...")
    
    packages = [
        ('telegram', 'python-telegram-bot'),
        ('google.genai', 'google-genai'),
        ('googleapiclient', 'google-api-python-client'),
        ('flask', 'flask'),
        ('httpx', 'httpx'),
        ('trafilatura', 'trafilatura'),
        ('transformers', 'transformers'),
        ('torch', 'torch')
    ]
    
    failed_imports = []
    
    for package, pip_name in packages:
        try:
            __import__(package)
            print(f"[OK] {package}: OK")
        except ImportError as e:
            print(f"[ERROR] {package}: Failed - {e}")
            failed_imports.append(pip_name)
    
    if failed_imports:
        print(f"\n[ERROR] Failed imports. Try: pip install {' '.join(failed_imports)}")
        return False
    else:
        print("\n[OK] All packages imported successfully!")
        return True

def main():
    """Run all tests."""
    print("Testing Telegram Bot Setup\n")
    
    env_ok = test_env_setup()
    imports_ok = test_imports()
    
    print("\n" + "="*50)
    if env_ok and imports_ok:
        print("Setup complete! Your bot is ready to run.")
        print("Next steps:")
        print("   1. Make sure you have real API keys in .env file")
        print("   2. Run: python main.py")
    else:
        print("Setup incomplete. Please fix the issues above.")
    print("="*50)

if __name__ == "__main__":
    main()