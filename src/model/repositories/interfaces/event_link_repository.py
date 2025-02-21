from abc import ABC, abstractmethod
from src.model.entities.event_link import EventLink

class EventLinkRepositoryInterface(ABC):
    @abstractmethod
    def insert(self, event_id: int, subscriber_id: int) -> str: pass

    @abstractmethod
    def display_event_link(self, event_id: int, subscriber_id: int) -> EventLink: pass
