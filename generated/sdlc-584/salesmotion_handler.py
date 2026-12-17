def get_or_create_customer_service_account(request: dict) -> dict:
    """POST /services/apexrest/vlocity_cmt/v1/integrationprocedure/BT_GetCSADetails"""
    customer_id = request.get('customerId')
    if not customer_id:
        return {"status": "rejected", "error": "Missing required field: customerId"}
    # Process the customer service account retrieval/creation logic here
    return {"status": "accepted", "customerServiceAccountId": "csa123"}
