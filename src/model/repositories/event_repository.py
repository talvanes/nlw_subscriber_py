from src.model.configs.connection import DbConnectionHandler
from src.model.entities.events import Events
from .interfaces.event_repository import EventRepositoryInterface

class EventRepository(EventRepositoryInterface):
    def insert(self, event_name: str) -> None:
        with DbConnectionHandler() as db:
            try:
                new_event = Events(name=event_name)
                db.session.add(new_event)
                db.session.commit()
            except Exception as err:
                db.session.rollback()
                raise err

    def display_event(self, event_name: str) -> Events:
        with DbConnectionHandler() as db:
            data = (
                db.session
                .query(Events)
                .filter(Events.name == event_name)
                .one_or_none()
            )
            return data
