
from abc import ABC, abstractmethod

from src.models.event import Event


class BaseCollector(ABC):
    """
    Common interface for all data collectors.
    """

    @abstractmethod
    def fetch_events(self) -> list[Event]:
        """
        Retrieve and return standardised Event objects.
        """
        pass
