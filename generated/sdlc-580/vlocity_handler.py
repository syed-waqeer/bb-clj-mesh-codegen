def handle(request):
    address = request.json.get('address')
    company_size = request.json.get('companySize')
    package_selection = request.json.get('packageSelection')
    if not address or not company_size or not package_selection:
        return {'status': 'error', 'message': 'Address, company size, and package selection are required.'}
    # Create address
    return {
        'status': 'success',
        'premisesId': 'prem456'
    }
