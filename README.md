# 🤖 AI News Agent

A fully automated daily AI news digest that fetches the top 10 AI stories from across the web, summarizes them using **Groq (Llama 3.3)**, and delivers a beautifully formatted email to your inbox every morning — no server required.

![GitHub Actions](https://github.com/sande231/News-Agent/actions/workflows/daily_digest.yml/badge.svg)

---

## Features

- Aggregates AI news from **TechCrunch, VentureBeat, Ars Technica, and The Verge**
- Uses **Groq's Llama 3.3 70B** to curate and summarize the top 10 stories
- Sends a **styled HTML email digest** via Gmail SMTP
- Runs automatically every morning via **GitHub Actions** — no Mac or server needed
- Fully free to run (Groq free tier + Gmail + GitHub Actions)

---

## How It Works

```
RSS Feeds → feedparser → Groq (Llama 3.3) → Gmail SMTP → Your Inbox
```

1. Fetches up to 30 articles from 4 AI news RSS feeds
2. Sends them to Groq's Llama 3.3 model to pick and summarize the top 10
3. Emails the formatted HTML digest to your Gmail address
4. Triggered daily at 7 AM EST via GitHub Actions cron schedule

---

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/sande231/News-Agent.git
cd News-Agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Get your API keys

| Key | Where to get it |
|-----|----------------|
| `GROQ_API_KEY` | [console.groq.com](https://console.groq.com) → API Keys |
| `GMAIL_ADDRESS` | Your Gmail address |
| `GMAIL_APP_PASSWORD` | [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords) (requires 2FA) |

### 4. Run locally

Create a `.env` file:

```env
GROQ_API_KEY=gsk_...
GMAIL_ADDRESS=you@gmail.com
GMAIL_APP_PASSWORD=xxxx xxxx xxxx xxxx
```

Then run:

```bash
python agent.py
```

### 5. Deploy to GitHub Actions (automated daily emails)

Add the three keys as **repository secrets** in your GitHub repo:

> Settings → Secrets and variables → Actions → New repository secret

| Secret name | Value |
|-------------|-------|
| `GROQ_API_KEY` | Your Groq API key |
| `GMAIL_ADDRESS` | Your Gmail address |
| `GMAIL_APP_PASSWORD` | Your Gmail App Password |

The workflow runs automatically at **7 AM EST every day**. You can also trigger it manually from the [Actions tab](https://github.com/sande231/News-Agent/actions).

---

## Configuration

| Setting | File | Default |
|---------|------|---------|
| Schedule time | `.github/workflows/daily_digest.yml` | `0 12 * * *` (7 AM EST) |
| Recipient email | `agent.py` | `sandeepshah2054@gmail.com` |
| News sources | `agent.py` | TechCrunch, VentureBeat, Ars Technica, The Verge |
| AI model | `agent.py` | `llama-3.3-70b-versatile` |

---

## Project Structure

```
News-Agent/
├── agent.py              # Main agent — fetches news and generates digest
├── email_sender.py       # Gmail SMTP sender
├── requirements.txt      # Python dependencies
├── .github/
│   └── workflows/
│       └── daily_digest.yml  # GitHub Actions schedule
└── .gitignore
```

---

## Tech Stack

- **[Groq](https://groq.com)** — Ultra-fast LLM inference (Llama 3.3 70B)
- **[feedparser](https://feedparser.readthedocs.io)** — RSS feed parsing
- **[Gmail SMTP](https://support.google.com/mail/answer/7126229)** — Email delivery
- **[GitHub Actions](https://github.com/features/actions)** — Free cloud scheduling

---

## License

MIT
