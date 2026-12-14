def validate_food_batches(data):
    name = data.get("name")
    quantity = data.get("quantity")
    unit = data.get("unit")

    if not isinstance(data, dict):
        return {"error": "Invalid request body"}
    
    if not name or not name.strip():
        return {"error": "Name is mandatory."}

    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0 :
        return {"error": "invalid quantity"}

    if not unit or not unit.strip():
        return {"error": "unit is required"}
    

    return {"message":"Product is " + name}


batch = {"name":"milk","quantity": 7, "unit": "litre"}

print(validate_food_batches(batch))