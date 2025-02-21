import pytest
from .subscriber_repository import SubscriberRepository

@pytest.mark.skip("Insert record into DB")
def test_insert_subscriber():
    subscriber_repo = SubscriberRepository()
    subscriber_info = {
        "name": "usersName",
        "email": "email@email.com",
        "event_id": 1
    }

    subscriber_repo.insert(subscriber_info)

@pytest.mark.skip("Display DB record")
def test_display_subscriber():
    subscriber_repo = SubscriberRepository()

    email = "email@email.com"
    event_id = 1

    resp = subscriber_repo.display_subscriber(email, event_id)
    print(resp.name)

@pytest.mark.skip("Get subscribers by event")
def test_get_ranking():
    subscriber_repo = SubscriberRepository()

    event_id = 2
    resp = subscriber_repo.get_ranking(event_id)

    for el in resp:
        print(f"Link: {el.link}, {el.total} subscribers")
