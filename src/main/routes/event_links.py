from flask import Blueprint, jsonify, request

from src.main.http_types.http_request import HttpRequest
from src.controllers.event_links.event_link_creator import EventLinkCreator
from src.model.repositories.event_link_repository import EventLinkRepository

event_link_route_bp = Blueprint("event_link_routes", __name__)

@event_link_route_bp.route("/event-links", methods=["POST"])
def store_event_link():
    event_link_repo = EventLinkRepository()
    event_link_creator = EventLinkCreator(event_link_repo)

    http_request = HttpRequest(request.json)
    http_response = event_link_creator.create(http_request)

    return jsonify(http_response.body), http_response.status_code
