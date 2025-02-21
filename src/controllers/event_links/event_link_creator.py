from src.main.http_types.http_request import HttpRequest
from src.main.http_types.http_response import HttpResponse
from src.model.repositories.interfaces.event_link_repository import EventLinkRepositoryInterface

class EventLinkCreator:
    def __init__(self, event_link_repo: EventLinkRepositoryInterface):
        self.__event_link_repo = event_link_repo

    def create(self, http_request: HttpRequest) -> HttpResponse:
        event_link_info = http_request.body["data"]
        event_id = event_link_info["event_id"]
        subscriber_id = event_link_info["subscriber_id"]

        self.__check_event_link(event_id, subscriber_id)
        new_link = self.__insert_event_link(event_id, subscriber_id)
        return self.__format_response(new_link, event_id, subscriber_id)

    def __check_event_link(self, event_id: int, subscriber_id: int) -> None:
        response = self.__event_link_repo.display_event_link(event_id, subscriber_id)
        if response: raise Exception(f"Subscriber #{subscriber_id} is already in Event #{event_id}!")

    def __insert_event_link(self, event_id: int, subscriber_id: int) -> str:
        new_link = self.__event_link_repo.insert(event_id, subscriber_id)
        return new_link

    def __format_response(self, new_link: str, event_id: int, subscriber_id: int) -> HttpResponse:
        return HttpResponse(
            body={
                "data": {
                    "type": "Event Link",
                    "count": 1,
                    "attributes": {
                        "link": new_link,
                        "event_id": event_id,
                        "subscriber_id": subscriber_id
                    }
                }
            },
            status_code=201
        )
