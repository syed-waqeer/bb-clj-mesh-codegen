def get_or_create_customer_service_account(request: dict) -> dict:
    """POST /services/apexrest/vlocity_cmt/v1/integrationprocedure/BT_GetCSADetails"""
    if 'customerId' not in request or not request['customerId']:
        return {"status": "rejected", "error": "Missing or empty required field: customerId"}
    # Process the customer service account creation or retrieval here
    return {"status": "accepted"}
