
import feedparser
from datetime import date

from src.data_collection.base_collector import BaseCollector
from src.models.event import Event


class RSSCollector(BaseCollector):
    """
    Collects geopolitical and technology-related news
    from RSS feeds.
    """

    def __init__(self, feeds: dict[str, str]):
        self.feeds = feeds

    def fetch_events(self) -> list[Event]:

        collected_events = []

        for source_name, feed_url in self.feeds.items():

            print(f"Collecting articles from {source_name}...")

            feed = feedparser.parse(feed_url)

            for article in feed.entries:

                title = article.get("title", "").strip()
                link = article.get("link", "").strip()

                if not title or not link:
                    continue

                description = article.get("summary", "")

                # Extract the publication date
                published_date = None

                date_info = (
                    article.get("published_parsed")
                    or article.get("updated_parsed")
                )

                if date_info:
                    published_date = date(*date_info[:3])

                # Create a standardised Event object
                event = Event(
                    title=title,
                    description=description,
                    country=None,
                    event_category="Unclassified",
                    source_name=source_name,
                    source_url=link,
                    event_date=published_date
                )

                collected_events.append(event)

        print(f"\nTotal articles collected: {len(collected_events)}")

        return collected_events
