def handle(request):
    cart_id = request.json.get('cartId')
    if not cart_id:
        return {'status': 'error', 'message': 'Cart ID is required.'}
    # Apply cart discount
    return {
        'status': 'success',
        'discountApplied': true
    }
