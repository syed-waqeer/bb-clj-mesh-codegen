def handle(request):
    cart_id = request.json.get('cartId')
    if not cart_id:
        return {'status': 'error', 'message': 'Cart ID is required.'}
    # Additional validation for user errors
    if not request.json.get('discountCode'):
        return {'status': 'error', 'message': 'Discount code is required.'}
    # Apply cart discount
    return {
        'status': 'success',
        'discountApplied': true
    }
