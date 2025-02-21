import random
from src.model.configs.connection import DbConnectionHandler
from src.model.entities.event_link import EventLink
from .interfaces.event_link_repository import EventLinkRepositoryInterface

class EventLinkRepository(EventLinkRepositoryInterface):
    def insert(self, event_id: int, subscriber_id: int) -> str:
        with DbConnectionHandler() as db:
            try:
                link_suffix=''.join(random.choices('0123456789', k=7))
                formatted_link=f'event-{event_id}-{subscriber_id}-{link_suffix}'

                new_event_link = EventLink(
                    event_id=event_id,
                    subscriber_id=subscriber_id,
                    link=formatted_link
                )
                db.session.add(new_event_link)
                db.session.commit()

                return formatted_link
            except Exception as err:
                db.session.rollback()
                raise err

    def display_event_link(self, event_id: int, subscriber_id: int) -> EventLink:
        with DbConnectionHandler() as db:
            data = (
                db.session
                .query(EventLink)
                .filter(
                    EventLink.event_id == event_id,
                    EventLink.subscriber_id == subscriber_id
                )
                .one_or_none()
            )
            return data

