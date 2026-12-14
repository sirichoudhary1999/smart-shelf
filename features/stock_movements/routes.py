from flask import Blueprint, request, jsonify
from features.stock_movements.validation import validate_stock_mvement
from features.stock_movements.services import consume_stock

stock_movements_bp = Blueprint("stock_movement", __name__)

@stock_movements_bp.route("/consume", methods=["POST"])
def consume_stock_route():
    request_data = request.get_json()
    result_data = validate_stock_mvement(request_data)

    if "error" in result_data:
        return jsonify(result_data), 400

    batch_id = request_data["batch_id"]
    quantity = request_data["quantity"]
    reason = request_data["reason"]

    response = consume_stock(batch_id, quantity, reason)
    if response.get("error_code") == "BATCH_NOT_FOUND":
        return jsonify(response), 404

    if response.get("error_code") == "INSUFFICIENT_STOCK":
        return jsonify(response), 409
    
    return jsonify(response), 200