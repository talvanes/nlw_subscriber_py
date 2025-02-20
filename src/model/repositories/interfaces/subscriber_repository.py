from abc import ABC, abstractmethod
from src.model.entities.subscribers import Subscribers

class SubscriberRepositoryInterface(ABC):
    @abstractmethod
    def insert(self, subscriber_info: dict) -> None: pass

    @abstractmethod
    def display_subscriber(self, email: str, event_id: int) -> Subscribers: pass
