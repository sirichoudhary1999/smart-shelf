from features.batches.data import data
from features.stock_movements.data import stock_movements

def consume_stock(batch_id, quantity, reason):
    batch = None
    for item in data:
        if item["id"] == batch_id:
            batch = item
            break

    if not batch:
        return {"error_code":"BATCH_NOT_FOUND "}

    existing_quantity = batch["quantity"]

    if quantity > existing_quantity :
        return {
            "error_code": "INSUFFICIENT_STOCK",
            "message": "Requested quantity exceeds the existing stock",
            "available_quantity": existing_quantity,
            "requested_quantity": quantity
        }
    else :
        quantity_after_usage = existing_quantity - quantity
        batch["quantity"] = quantity_after_usage
        movement = {
            "batch_id" : batch["id"],
            "quantity" : quantity,
            "reason": reason,
            "movement_type": "USAGE"
        }
        stock_movements.append(movement)
        return {
            "previous_quantity": existing_quantity,
            "requested_quantity": quantity,
            "instock_after_usage": quantity_after_usage,
            "message": "Stock available"
        }

if __name__ == "__main__":
    result = consume_stock(2, 2, "Restaurant usage")

    print(result)
    print(data)
    print(stock_movements)