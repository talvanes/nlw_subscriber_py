import pytest
from .event_repository import EventRepository

@pytest.mark.skip("Insert record into DB")
def test_insert_event():
    event_repo = EventRepository()
    event_name = "testEvent"

    event_repo.insert(event_name)

@pytest.mark.skip("Display DB record")
def test_display_event():
    event_repo = EventRepository()
    event_name = "testEvent"

    event = event_repo.display_event(event_name)
    print(event)
    print(event.name)
    print(event.id)
