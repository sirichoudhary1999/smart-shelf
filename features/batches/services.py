from features.batches.data import data

def create_batch_item(req_data):

    new_batch_id = max((item["id"] for item in data), default=0) + 1
    input_data = {
        "id": new_batch_id,
        "name": req_data["name"],
        "quantity": req_data["quantity"],
        "unit": req_data["unit"]
    }

    data.append(input_data)

    return input_data

def get_all_batch_items():

    return data

def get_batchItem_byId(bacthId):

    for item in data:
        if item["id"] == bacthId:
            return item
    return None

def update_batch_item(batchId, req_data):

    for item in data:
        if item["id"] == batchId:
            item["quantity"] = req_data["quantity"]
            item["unit"] = req_data["unit"]
            item["name"] = req_data["name"]
            return item

    return None

def delete_batch_item(batchId):

    for item in data:
        if item["id"] == batchId:
            data.remove(item)
            return {"message": "Item deleted successfully"}

    return None
