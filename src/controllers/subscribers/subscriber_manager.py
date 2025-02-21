from src.main.http_types.http_request import HttpRequest
from src.main.http_types.http_response import HttpResponse
from src.model.entities.subscribers import Subscribers
from src.model.repositories.interfaces.subscriber_repository import SubscriberRepositoryInterface

class SubscriberManager:
    def __init__(self, subscriber_repo: SubscriberRepositoryInterface):
        self.__subscriber_repo = subscriber_repo

    def get_subscribers_by_link(self, http_request: HttpRequest) -> HttpResponse:
        link = http_request.params["link"]
        event_id = http_request.params["event_id"]

        subscribers = self.__subscriber_repo.display_subscribers_by_link(link, event_id)
        return self.__format_subscribers_by_link(subscribers)

    def get_event_rankings(self, http_request: HttpRequest) -> HttpResponse:
        event_id = http_request.params["event_id"]
        event_rankings = self.__subscriber_repo.get_ranking(event_id)
        return self.__format_event_rankings(event_rankings)

    def __format_subscribers_by_link(self, subscribers: list[Subscribers]) -> HttpResponse:
        formatted_subscribers = [{
            "name": subscriber.name,
            "email": subscriber.email
        } for subscriber in subscribers];

        return HttpResponse(
            body={
                "data": {
                    "type": "Subscribers",
                    "count": len(formatted_subscribers),
                    "attributes": formatted_subscribers
                }
            }
        )

    def __format_event_rankings(self, event_rankings: list) -> HttpResponse:
        formatted_rankings = [{
            "link": place.link,
            "total": place.total
        } for place in event_rankings];

        return HttpResponse(
            body={
                "data": {
                    "type": "Ranking",
                    "count": len(formatted_rankings),
                    "attributes": formatted_rankings
                }
            }
        )
