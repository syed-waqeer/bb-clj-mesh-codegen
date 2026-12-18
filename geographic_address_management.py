import requests

class GeographicAddressManagement:
    BASE_URL = 'https://api.example.com/common/geographicAddressManagement/v1'

    def get_geographic_address(self, address_id):
        if not address_id:
            return {'error': 'Invalid input, address_id is required.'}, 400
        url = f'{self.BASE_URL}/geographicAddress/{address_id}'
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            return {'error': 'Failed to fetch address.'}, response.status_code

# Example usage:
# if __name__ == '__main__':
#     manager = GeographicAddressManagement()
#     try:
#         address_details = manager.get_geographic_address('12345')
#         print(address_details)
#     except Exception as e:
#         print(f'Error fetching address: {e}')
