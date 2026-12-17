def submit_order_tmf622_v5_patch(request: dict) -> dict:
    """PATCH /tmf/productordermanagement/v5/productOrder/{id}"""
    order_id = request.get('id')
    order_details = request.get('orderDetails')

    if not order_id or not order_details:
        return {"status": "rejected", "error": "Missing required fields: id or orderDetails"}

    # Process the order submission logic here
    return {"status": "accepted", "orderReference": "ORD-" + order_id}
