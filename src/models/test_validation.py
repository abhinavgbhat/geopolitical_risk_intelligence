
from pydantic import ValidationError

from src.models.event import Event


try:
    event = Event(
        title="",
        source_name="Test Source",
        source_url="not-a-valid-url"
    )

    print(event)

except ValidationError as error:
    print("Validation failed!")
    print(error)
