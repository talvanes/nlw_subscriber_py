from flask import Blueprint, jsonify, request
from src.main.http_types.http_response import HttpResponse
from src.main.http_types.http_request import HttpRequest
from src.validators.event_creation_validator import event_creation_validator

event_route_bp = Blueprint("event_routes", __name__)

@event_route_bp.route("/events", methods=["POST"])
def store_event():
    event_creation_validator(request)
    http_request = HttpRequest(request.json)
    print(http_request.body)

    http_response = HttpResponse(body={ "estou": "aqui" }, status_code=201)

    return jsonify(http_response.body), http_response.status_code
