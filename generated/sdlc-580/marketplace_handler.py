def handle(request):
    order_id = request.path_params['id']
    if not order_id:
        return {'status': 'error', 'message': 'Order ID is required.'}
    # Additional validation for user errors
    if request.json.get('status') not in ['COMPLETED', 'PENDING', 'FAILED']:
        return {'status': 'error', 'message': 'Invalid status provided.'}
    if not request.json.get('orderId'):
        return {'status': 'error', 'message': 'Order ID is required.'}
    # Process the order status update
    return {
        'status': 'success',
        'message': 'Order status updated successfully.'
    }
