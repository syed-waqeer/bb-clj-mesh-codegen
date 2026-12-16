def handle(request: dict) -> dict:
    """
    POST /bt/marketplace/status-callback-service/v1/status/tmf622/{id}
    """
    order_id = request.get('id')
    if not order_id or not order_id.isdigit():
        return {
            "status": "error",
            "message": "Invalid order ID."
        }
    # Process the order notification based on the order_id
    # Here you would include the logic to handle the order notification
    return {
        "status": "success",
        "message": "Order notification processed successfully."
    }
