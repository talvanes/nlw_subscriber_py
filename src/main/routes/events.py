from flask import Blueprint, jsonify, request

from src.main.http_types.http_request import HttpRequest
from src.controllers.events.event_creator import EventCreator
from src.model.repositories.event_repository import EventRepository
from src.validators.event_creation_validator import event_creation_validator

event_route_bp = Blueprint("event_routes", __name__)

@event_route_bp.route("/events", methods=["POST"])
def store_event():
    event_creation_validator(request)

    event_repo = EventRepository()
    event_creator = EventCreator(event_repo)

    http_request = HttpRequest(request.json)
    http_response = event_creator.create(http_request)

    return jsonify(http_response.body), http_response.status_code
