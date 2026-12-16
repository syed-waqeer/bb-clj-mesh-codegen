def handle(request):
    order_id = request.path_params['id']
    if not order_id:
        return {'status': 'error', 'message': 'Order ID is required.'}
    # Process the order status update
    return {
        'status': 'success',
        'message': 'Order status updated successfully.'
    }
