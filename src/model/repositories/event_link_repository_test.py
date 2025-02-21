import pytest
from .event_link_repository import EventLinkRepository

@pytest.mark.skip("Insert record into DB")
def test_insert_event_link():
    event_id = 2
    subscriber_id = 3

    event_link_repo = EventLinkRepository()
    event_link_repo.insert(event_id, subscriber_id)
