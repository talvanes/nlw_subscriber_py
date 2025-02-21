from abc import ABC, abstractmethod
from src.model.entities.subscribers import Subscribers
from src.model.entities.event_link import EventLink

class SubscriberRepositoryInterface(ABC):
    @abstractmethod
    def insert(self, subscriber_info: dict) -> None: pass

    @abstractmethod
    def display_subscriber(self, email: str, event_id: int) -> Subscribers: pass

    @abstractmethod
    def display_subscribers_by_link(self, link: str, event_id: int) -> list[EventLink]: pass

    @abstractmethod
    def get_ranking(self, event_id: int) -> list[tuple]: pass
