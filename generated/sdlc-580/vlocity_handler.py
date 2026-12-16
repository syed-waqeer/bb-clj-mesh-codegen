def handle(request):
    address = request.json.get('address')
    company_size = request.json.get('companySize')
    package_selection = request.json.get('packageSelection')
    if not address or not company_size or not package_selection:
        return {'status': 'error', 'message': 'Address, company size, and package selection are required.'}
    # Additional validation for company size and package selection
    if company_size not in ['1-10', '11-50', '51-100', '101-500']:
        return {'status': 'error', 'message': 'Invalid company size provided.'}
    if package_selection not in ['basic', 'premium', 'enterprise']:
        return {'status': 'error', 'message': 'Invalid package selection provided.'}
    # Create address
    return {
        'status': 'success',
        'premisesId': 'prem456'
    }
