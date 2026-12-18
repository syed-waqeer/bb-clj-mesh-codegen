def product_order_notification_tmf622_v4(request: dict) -> dict:
    """POST /bt/marketplace/status-callback-service/v1/status/tmf622/{id}"""
    if 'id' not in request or not request['id']:
        return {"status": "rejected", "error": "Missing or empty required field: id"}
    # Process the notification here
    return {"status": "accepted"}
