from flask import Blueprint, jsonify, request

from src.main.http_types.http_request import HttpRequest
from src.controllers.subscribers.subscriber_creator import SubscriberCreator
from src.controllers.subscribers.subscriber_manager import SubscriberManager
from src.model.repositories.subscriber_repository import SubscriberRepository
from src.validators.subscriber_creation_validator import subscriber_creation_validator

subscriber_route_bp = Blueprint("subscriber_routes", __name__)

@subscriber_route_bp.route("/subscribers", methods=["POST"])
def store_subscriber():
    subscriber_creation_validator(request)

    subs_repo = SubscriberRepository()
    subs_creator = SubscriberCreator(subs_repo)

    http_request = HttpRequest(request.json)
    http_response = subs_creator.create(http_request)

    return jsonify(http_response.body), http_response.status_code

@subscriber_route_bp.route("/subscribers/link/<link>/event/<event_id>", methods=["GET"])
def get_subscribers_by_link(link, event_id):
    subs_repo = SubscriberRepository()
    subs_manager = SubscriberManager(subs_repo)

    http_request = HttpRequest(params={ "link": link, "event_id": event_id })
    http_response = subs_manager.get_subscribers_by_link(http_request)

    return jsonify(http_response.body), http_response.status_code

@subscriber_route_bp.route("/subscribers/ranking/event/<event_id>", methods=["GET"])
def get_event_rankings(event_id):
    subs_repo = SubscriberRepository()
    subs_manager = SubscriberManager(subs_repo)

    http_request = HttpRequest(params={ "event_id": event_id })
    http_response = subs_manager.get_event_rankings(http_request)

    return jsonify(http_response.body), http_response.status_code
