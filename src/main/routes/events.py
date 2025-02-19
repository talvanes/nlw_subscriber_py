from flask import Blueprint, jsonify

event_route_bp = Blueprint("event_routes", __name__)

@event_route_bp.route("/events", methods=["POST"])
def store_event():
    return jsonify({ "estou": "aqui" }), 201
