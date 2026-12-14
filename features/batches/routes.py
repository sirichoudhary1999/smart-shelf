from flask import Blueprint, request, jsonify
from features.batches.validation import validate_food_batches
from features.batches.services import create_batch_item, get_all_batch_items, get_batchItem_byId, update_batch_item, delete_batch_item

batches_bp = Blueprint("batches", __name__)

@batches_bp.route("/addBatchItem", methods=["POST"])
def create_batch():
    req_data = request.get_json()

    result = validate_food_batches(req_data)

    if "error" in result:
        return jsonify(result), 400

    created_item = create_batch_item(req_data)

    return jsonify(created_item), 201

@batches_bp.route("/getBatchItem", methods=["GET"])
def get_batches():
    batch_items = get_all_batch_items()
    return jsonify(batch_items), 200

@batches_bp.route("/getBatchItem/<int:batch_id>", methods=["GET"])
def get_batcheItem(batch_id):

    batch_item = get_batchItem_byId(batch_id)
    if batch_item is None:
            return ({"error": "Item not found"}), 404
        
    return jsonify(batch_item), 200


@batches_bp.route("/updateBatchItem/<int:batch_id>", methods=["PUT"])
def update_batchItem(batch_id):
    req_data = request.get_json()

    result = validate_food_batches(req_data)

    if "error" in result:
        return jsonify(result), 400

    item = update_batch_item(batch_id, req_data)

    if item is None:
        return ({"error": "Item not found"}), 404
    
    return jsonify(item), 200


@batches_bp.route("/deleteBatchItem/<int:batch_id>", methods=["DELETE"])
def delete_batchItem(batch_id):

    result = delete_batch_item(batch_id)

    if result is None:
        return ({"error": "Item not found"}), 404
    
    return jsonify(result), 200