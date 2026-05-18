#!/usr/bin/env python3
"""Daily AI news digest agent — fetches top 10 AI stories and emails them."""

import os
import sys
import ssl
import certifi
import urllib.request
import feedparser
from groq import Groq
from datetime import datetime
from dotenv import load_dotenv
from email_sender import send_email

RECIPIENT = "sandeepshah2054@gmail.com"

NEWS_FEEDS = [
    "https://techcrunch.com/category/artificial-intelligence/feed/",
    "https://venturebeat.com/category/ai/feed/",
    "https://feeds.arstechnica.com/arstechnica/technology-lab",
    "https://www.theverge.com/rss/index.xml",
]

SSL_CTX = ssl.create_default_context(cafile=certifi.where())

SYSTEM_PROMPT = (
    "You are an expert AI news curator who writes crisp, informative digests "
    "for busy technology professionals. Your summaries are accurate, unbiased, "
    "and highlight practical implications."
)


USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"


def fetch_feed(url: str) -> list:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, context=SSL_CTX, timeout=15) as resp:
            raw = resp.read()
        return feedparser.parse(raw).entries
    except Exception as e:
        print(f"  Warning: could not fetch {url}: {e}")
        return []


def fetch_articles() -> list[dict]:
    seen_titles: set[str] = set()
    articles: list[dict] = []

    for url in NEWS_FEEDS:
        for entry in fetch_feed(url):
            title = entry.get("title", "").strip()
            if not title or title in seen_titles:
                continue
            seen_titles.add(title)
            articles.append(
                {
                    "title": title,
                    "link": entry.get("link", ""),
                    "summary": entry.get("summary", ""),
                    "published": entry.get("published", ""),
                    "source": entry.get("source", {}).get("title", "Unknown"),
                }
            )
        if len(articles) >= 30:
            break

    return articles[:30]


def build_digest_html(articles: list[dict]) -> str:
    client = Groq(api_key=os.environ["GROQ_API_KEY"])

    articles_text = "\n\n---\n\n".join(
        f"Title: {a['title']}\n"
        f"Source: {a['source']}\n"
        f"Published: {a['published']}\n"
        f"URL: {a['link']}\n"
        f"Snippet: {a['summary'][:300]}"
        for a in articles
    )

    today = datetime.now().strftime("%A, %B %d, %Y")

    prompt = f"""From the articles below, select the 10 most newsworthy and varied AI stories for {today}.

Return a complete, self-contained HTML fragment (start with <div ...>) styled for a clean email digest. Use this structure:

- A styled header with the title "🤖 Daily AI Digest" and the date {today}
- 10 numbered story cards, each with:
    - Story number + bold title linked to the URL
    - Source name and publication date (small, gray text)
    - 2–3 sentence summary explaining what happened and why it matters
- A footer with a small note: "Powered by Groq · {today}"

Styling guidelines:
- Font: system-ui or Arial, 16px base
- Background: #f8f9fa page, white #ffffff cards with 1px #e0e0e0 border and 12px border-radius
- Accent color for header: #1a1a2e (dark navy), white text
- Links in deep blue #1565c0
- Max-width 680px, centered, padding 24px
- No external CSS/fonts — inline styles only

Articles:
{articles_text}

Return ONLY the HTML. No markdown fences, no explanation."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        max_tokens=4096,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )

    return response.choices[0].message.content.strip()


def main():
    load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

    if not os.environ.get("GROQ_API_KEY"):
        sys.exit("Error: GROQ_API_KEY not set. Add it to ai_news_agent/.env")

    print(f"[{datetime.now():%H:%M:%S}] Fetching AI news...")
    articles = fetch_articles()
    if not articles:
        sys.exit("Error: Could not fetch any articles. Check your internet connection.")
    print(f"[{datetime.now():%H:%M:%S}] Fetched {len(articles)} articles.")

    print(f"[{datetime.now():%H:%M:%S}] Generating digest with Groq...")
    html = build_digest_html(articles)

    subject = f"🤖 Daily AI Digest — {datetime.now().strftime('%B %d, %Y')}"
    print(f"[{datetime.now():%H:%M:%S}] Sending email to {RECIPIENT}...")
    send_email(to=RECIPIENT, subject=subject, html_body=html)

    print(f"[{datetime.now():%H:%M:%S}] Done!")


if __name__ == "__main__":
    main()
