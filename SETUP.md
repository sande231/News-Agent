# AI News Agent — Setup Guide

## Step 1: Add your Anthropic API Key

Edit `.env` and paste your key:
```
ANTHROPIC_API_KEY=sk-ant-...
```
Get it from: https://console.anthropic.com/keys

---

## Step 2: Set up Gmail API (OAuth)

### 2a. Create Google Cloud credentials

1. Go to https://console.cloud.google.com/
2. Create a new project (e.g. "AI News Agent")
3. Enable the **Gmail API**:
   - APIs & Services → Library → search "Gmail API" → Enable
4. Create OAuth credentials:
   - APIs & Services → Credentials → Create Credentials → **OAuth client ID**
   - Application type: **Desktop app**
   - Name: "AI News Agent"
   - Click **Create**
5. Download the JSON → rename it to **`credentials.json`**
6. Move `credentials.json` into this folder: `/Users/sandeep/ai_news_agent/`

### 2b. Authorize the app (one-time)

Run this once — a browser window will open asking you to log in with your Gmail account:

```bash
cd /Users/sandeep/ai_news_agent
python3 agent.py
```

After you approve, a `token.json` file is saved and no browser prompt will appear again.

---

## Step 3: Test it manually

```bash
cd /Users/sandeep/ai_news_agent
python3 agent.py
```

Check your inbox at sandeepshah2054@gmail.com — you should get the digest within ~30 seconds.

---

## Step 4: Schedule daily emails at 8 AM

```bash
cp /Users/sandeep/ai_news_agent/com.sandeep.ainews.plist ~/Library/LaunchAgents/
launchctl load ~/Library/LaunchAgents/com.sandeep.ainews.plist
```

To confirm it's registered:
```bash
launchctl list | grep ainews
```

To stop the schedule:
```bash
launchctl unload ~/Library/LaunchAgents/com.sandeep.ainews.plist
```

To change the time (default 8:00 AM), edit the `Hour` and `Minute` values in `com.sandeep.ainews.plist` and reload it.

---

## Logs

- Output: `/Users/sandeep/ai_news_agent/agent.log`
- Errors: `/Users/sandeep/ai_news_agent/agent_error.log`
