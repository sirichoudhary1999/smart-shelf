def validate_stock_mvement(data): 
    batch_id = data.get("batch_id")
    quantity = data.get("quantity")
    reason   = data.get("reason")

    if not isinstance(batch_id, int) or isinstance(batch_id, bool) or batch_id <= 0:
        return {"error": "Batch Id is required"}
    if not isinstance(quantity, (int, float)) or isinstance(quantity, bool) or quantity <= 0 :
        return {"error": "Quantity of usage is required"}
    if not reason.strip() or not isinstance(reason, str) :
        return {"error": "Reason of usage is required"}

    return data

data = [
    {"batch_id": 1, "quantity": 10, "reason": "Restaurant usage"},
    {"batch_id": -1, "quantity": 2.5, "reason": "   "},
    {"batch_id": "one", "quantity": -5, "reason": "Restaurant usage"},
    {"batch_id": 1, "quantity": True, "reason": "   "}
]

print(validate_stock_mvement(data[0]))
print(validate_stock_mvement(data[1]))
print(validate_stock_mvement(data[2]))
print(validate_stock_mvement(data[3]))
