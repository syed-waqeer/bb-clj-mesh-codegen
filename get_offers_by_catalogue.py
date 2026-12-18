import requests

class VlocityAPI:
    BASE_URL = 'https://api.example.com/services/apexrest/vlocity_cmt/v3'

    def __init__(self, catalog_code):
        self.catalog_code = catalog_code

    def get_offers(self):
        if not self.catalog_code:
            return {'error': 'Invalid input, catalog_code is required.'}, 400
        url = f'{self.BASE_URL}/catalogs/{self.catalog_code}/offers'
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            return {'error': 'Failed to fetch offers.'}, response.status_code

# Example usage:
# if __name__ == '__main__':
#     catalog_code = 'your_catalog_code_here'
#     vlocity_api = VlocityAPI(catalog_code)
#     try:
#         offers = vlocity_api.get_offers()
#         print(offers)
#     except Exception as e:
#         print(f'Error fetching offers: {e}')
