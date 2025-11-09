# API Keys Setup Guide

## Required API Keys

Your bot needs 4 API keys to work properly. Follow these steps to get them:

### 1. Telegram Bot Token
1. Go to https://t.me/BotFather
2. Start a chat with BotFather
3. Send `/newbot` command
4. Follow the instructions to create your bot
5. Copy the token (looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)
6. Replace `your_telegram_bot_token_here` in `.env` file

### 2. Gemini API Key
1. Go to https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the API key (looks like: `AIzaSyA...`)
5. Replace `your_gemini_api_key_here` in `.env` file

### 3. Google API Key
1. Go to https://console.cloud.google.com/apis/credentials
2. Create a new project or select existing one
3. Click "Create Credentials" > "API Key"
4. Enable "Custom Search API" for your project
5. Copy the API key
6. Replace `your_google_api_key_here` in `.env` file

### 4. Google Custom Search Engine ID
1. Go to https://programmablesearchengine.google.com/controlpanel/create
2. Add sites to search (or use `*` for entire web)
3. Create the search engine
4. Go to "Control Panel" > "Basics"
5. Copy the "Search engine ID" (looks like: `a1b2c3d4e5f6g7h8i`)
6. Replace `your_google_cse_id_here` in `.env` file

## Testing Your Setup

After adding all API keys, run:
```bash
python test_setup.py
```

## Running the Bot

Once all API keys are configured:
```bash
python main.py
```

## Troubleshooting

- Make sure there are no spaces around the `=` in `.env` file
- Don't use quotes around the API keys
- Keep the `.env` file private and never commit it to version control