
from datetime import date

from src.models.event import Event
from src.database.event_repository import save_events


test_event = Event(
    title="Semiconductor export restrictions announced",
    description="A government announces new semiconductor export restrictions.",
    country="China",
    event_category="Technology",
    source_name="Portfolio Test",
    source_url="https://example.com/test-event",
    event_date=date.today()
)

try:
    count = save_events([test_event])

    print(f"Successfully inserted {count} event(s)!")

except Exception as error:
    print("Failed to save event:")
    print(error)
