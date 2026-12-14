
from datetime import date

from src.models.event import Event


event = Event(
    title="New semiconductor export restrictions announced",
    description="A government announces new export restrictions.",
    country="China",
    event_category="Technology",
    source_name="Test Source",
    source_url="https://example.com",
    event_date=date.today()
)

print("Valid event:")
print(event)

print("\nEvent as dictionary:")
print(event.model_dump(mode="json"))
