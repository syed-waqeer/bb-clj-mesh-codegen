def submit_order_tmf622_patch(request: dict) -> dict:
    """PATCH /tmf/productordermanagement/v5/productOrder/{id}"""
    order_id = request.get('id')
    status = request.get('status')

    if not order_id or not status:
        return {"status": "rejected", "message": "Missing required fields: id or status."}

    # Logic to submit the order would go here
    return {"status": "accepted", "message": "Order submitted successfully."}
