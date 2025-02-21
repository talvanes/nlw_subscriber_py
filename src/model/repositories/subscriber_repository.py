from sqlalchemy import func, desc
from src.model.configs.connection import DbConnectionHandler
from src.model.entities.subscribers import Subscribers
from src.model.entities.event_link import EventLink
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

    def display_subscribers_by_link(self, link: str, event_id: int) -> list[Subscribers]:
        with DbConnectionHandler() as db:
            data = (
                db.session
                .query(Subscribers)
                .filter(
                    Subscribers.link == link,
                    Subscribers.event_id == event_id
                )
                .all()
            )
            return data

    def get_ranking(self, event_id: int) -> list[tuple]:
        with DbConnectionHandler() as db:
            result = (
                db.session
                .query(
                    Subscribers.link,
                    func.count(Subscribers.id).label("total")
                )
                .filter(
                    Subscribers.event_id == event_id,
                    Subscribers.link.isnot(None)
                )
                .group_by(Subscribers.link)
                .order_by(desc("total"))
                .all()
            )
            return result
