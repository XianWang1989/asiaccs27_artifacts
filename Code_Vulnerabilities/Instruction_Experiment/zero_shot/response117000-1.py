import feedparser

def fetch_all_articles(base_feed_url, max_pages=10):
    all_entries = []
    
    for page in range(1, max_pages + 1):
        feed_url = f"{base_feed_url}?paged={page}"  # or "?page=", "?p=", etc. depending on the feed
        print(f"Fetching: {feed_url}")
        feed = feedparser.parse(feed_url)
        
        if not feed.entries:
            break  # no more articles

        all_entries.extend(feed.entries)

    return all_entries

# Example usage
rss_url = "https://example.com/feed"  # Replace with your RSS feed URL
articles = fetch_all_articles(rss_url, max_pages=5)

# Print titles of all articles
for i, entry in enumerate(articles, 1):
    print(f"{i}. {entry.title}")
