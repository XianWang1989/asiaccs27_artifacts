import feedparser
import requests

def read_all_articles(rss_url):
    all_entries = []
    next_url = rss_url

    while next_url:
        print(f"Fetching: {next_url}")
        response = requests.get(next_url)
        feed = feedparser.parse(response.content)

        all_entries.extend(feed.entries)

        # Look for a 'next' link in feed.links
        next_link = next((link.href for link in feed.feed.get("links", []) if link.rel == "next"), None)
        next_url = next_link

    return all_entries

# Example RSS feed with pagination (replace with actual feed that supports pagination)
rss_feed_url = "https://example.com/rss"

articles = read_all_articles(rss_feed_url)

# Print titles
for i, entry in enumerate(articles, 1):
    print(f"{i}. {entry.title}")
