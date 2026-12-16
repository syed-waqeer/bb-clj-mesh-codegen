def get_or_create_customer_service_account(request: dict) -> dict:
    """POST /services/apexrest/vlocity_cmt/v1/integrationprocedure/BT_GetCSADetails"""
    customer_id = request.get('customerId')

    if not customer_id:
        return {"status": "rejected", "message": "Missing required field: customerId."}

    # Logic to get or create the customer service account would go here
    return {"status": "accepted", "customerServiceAccountId": "csa123"}
