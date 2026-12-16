def cart_discount(request: dict) -> dict:
    """POST /v1/discount-service/cart-discount/"""
    cart_id = request.get('cartId')
    discount_code = request.get('discountCode')

    if not cart_id or not discount_code:
        return {"status": "rejected", "message": "Missing required fields: cartId or discountCode."}

    # Logic to apply the discount would go here
    return {"status": "accepted", "discountAmount": 10}
