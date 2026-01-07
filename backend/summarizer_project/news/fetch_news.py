import feedparser
from datetime import datetime
from django.utils import timezone
from .models import Article
from .gemini_utils import summarize_article

RSS_FEEDS = [
    "https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml",
    "https://www.reuters.com/rssFeed/topNews",
]

def fetch_and_summarize():
    """
    Fetch latest articles from RSS feeds, summarize them in English and French
    using Gemini API, and save to the database.
    """
    for feed_url in RSS_FEEDS:
        feed = feedparser.parse(feed_url)

        for entry in feed.entries[:5]:  # Limit to top 5 per feed
            # Avoid duplicates
            if Article.objects.filter(url=entry.link).exists():
                continue

            # Extract content and published date safely
            content = entry.get("summary") or entry.get("description") or ""
            published = getattr(entry, "published_parsed", None)
            published_at = (
                timezone.make_aware(datetime(*published[:6])) if published else timezone.now()
            )

            # Create the base article first
            article = Article.objects.create(
                title=entry.get("title", "Untitled Article"),
                content=content,
                url=entry.link,
                published_at=published_at,
            )

            # Summarize with Gemini (handle API errors gracefully)
            try:
                article.summary = summarize_article(content, target_language="en")
            except Exception as e:
                print(f"[Warning] English summary failed for {article.title}: {e}")
                article.summary = "Summary unavailable."

            try:
                article.translated_summary = summarize_article(content, target_language="fr")
            except Exception as e:
                print(f"[Warning] French summary failed for {article.title}: {e}")
                article.translated_summary = "Résumé indisponible."

            article.save()
