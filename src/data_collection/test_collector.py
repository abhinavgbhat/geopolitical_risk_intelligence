
from datetime import date

from src.data_collection.base_collector import BaseCollector
from src.models.event import Event


class TestCollector(BaseCollector):

    def fetch_events(self) -> list[Event]:

        event = Event(
            title="Test geopolitical event",
            description="A test event involving technology.",
            country="India",
            event_category="Technology",
            source_name="Test Source",
            source_url="https://example.com",
            event_date=date.today()
        )

        return [event]


collector = TestCollector()

events = collector.fetch_events()

for event in events:
    print(event)
