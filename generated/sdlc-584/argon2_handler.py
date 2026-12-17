def cart_discount(request: dict) -> dict:
    """POST /v1/discount-service/cart-discount/"""
    cart_id = request.get('cartId')
    discount_code = request.get('discountCode')
    if not cart_id or not discount_code:
        return {"status": "rejected", "error": "Missing required fields: cartId or discountCode"}
    # Process the discount application logic here
    return {"status": "accepted", "discountAmount": 10.0}
