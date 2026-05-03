from flask import Blueprint, request, jsonify

api_bp = Blueprint("api_senzori", __name__)

data_store = {
    "temp": 0,
    "hum": 0,
    "motion": 0,
    "air": 0,
    "gas": 0

}

@api_bp.route("/send", methods=["POST"])
def receive_data():
    global data_store
    data = request.json

    if data:
        for key in data_store.keys():
            if key in data:
                data_store[key] = data[key]
        return jsonify({"status": "ok"}), 200

    return jsonify({"status": "error"}), 400