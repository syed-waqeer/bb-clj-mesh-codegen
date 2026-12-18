def cart_discount(request: dict) -> dict:
    """POST /v1/discount-service/cart-discount/"""
    if 'cartId' not in request or not request['cartId']:
        return {"status": "rejected", "error": "Missing or empty required field: cartId"}
    if 'discountCode' not in request or not request['discountCode']:
        return {"status": "rejected", "error": "Missing or empty required field: discountCode"}
    # Process the discount application here
    return {"status": "accepted"}
