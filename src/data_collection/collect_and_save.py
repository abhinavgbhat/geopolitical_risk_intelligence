
from src.data_collection.rss_collector import RSSCollector
from src.database.event_repository import save_events


news_feeds = {
    "BBC World News": "https://feeds.bbci.co.uk/news/world/rss.xml",
    "BBC Business News": "https://feeds.bbci.co.uk/news/business/rss.xml"
}


# Step 1: Collect articles
collector = RSSCollector(news_feeds)

events = collector.fetch_events()


# Step 2: Save articles into PostgreSQL
print("\nSaving articles to PostgreSQL...")

inserted_count = save_events(events)


# Step 3: Display results
skipped_count = len(events) - inserted_count

print("\n========== COLLECTION SUMMARY ==========")
print(f"Articles collected: {len(events)}")
print(f"New articles saved: {inserted_count}")
print(f"Duplicate articles skipped: {skipped_count}")
