
from datetime import date
from pydantic import BaseModel, HttpUrl, ConfigDict, Field


class Event(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1)
    description: str | None = None
    country: str | None = None
    event_category: str | None = None
    source_name: str = Field(min_length=1)
    source_url: HttpUrl
    event_date: date | None = None
