from src.model.configs.connection import DbConnectionHandler
from src.model.entities.subscribers import Subscribers
from .interfaces.subscriber_repository import SubscriberRepositoryInterface

class SubscriberRepository(SubscriberRepositoryInterface):
    def insert(self, subscriber_info: dict) -> None:
        with DbConnectionHandler() as db:
            try:
                new_subscriber = Subscribers(
                    name=subscriber_info.get("name"),
                    email=subscriber_info.get("email"),
                    link=subscriber_info.get("link"),
                    event_id=subscriber_info.get("event_id")
                )
                db.session.add(new_subscriber)
                db.session.commit()
            except Exception as err:
                db.session.rollback()
                raise err

    def display_subscriber(self, email: str, event_id: int) -> Subscribers:
        with DbConnectionHandler() as db:
            data = (
                db.session
                    .query(Subscribers)
                    .filter(
                        Subscribers.email == email,
                        Subscribers.event_id == event_id
                    )
                    .one_or_none()
                )
            return data
