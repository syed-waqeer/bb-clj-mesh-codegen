def handle(request: dict) -> dict:
    """
    POST /v1/discount-service/cart-discount/
    """
    cart_id = request.get('cartId')
    discount_code = request.get('discountCode')
    if not cart_id or not discount_code:
        return {
            "status": "error",
            "message": "Invalid cart ID or discount code."
        }
    # Apply the discount logic based on the cart_id and discount_code
    # Here you would include the logic to calculate the discount
    return {
        "status": "success",
        "discountAmount": 10.0
    }
