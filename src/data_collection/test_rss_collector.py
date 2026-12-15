
from src.data_collection.rss_collector import RSSCollector


# RSS feeds that our platform will monitor
news_feeds = {
    "BBC World News": "https://feeds.bbci.co.uk/news/world/rss.xml",

    "BBC Business News": "https://feeds.bbci.co.uk/news/business/rss.xml"
}


# Create our RSS collector
collector = RSSCollector(news_feeds)


# Collect articles
events = collector.fetch_events()


# Display the collected articles
print("\n========== COLLECTED ARTICLES ==========\n")

for event in events:

    print("Title:", event.title)
    print("Source:", event.source_name)
    print("URL:", event.source_url)
    print("Description:", event.description[:200] if event.description else "No description")
    print("Publication Date:", event.event_date)
    print("-" * 70)
