from flask import Blueprint, jsonify, request

from src.main.http_types.http_request import HttpRequest
from src.controllers.subscribers.subscriber_creator import SubscriberCreator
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
