import requests

class SmartCommsAPI:
    BASE_URL = 'https://api.example.com/one/oauth2/api/v8'

    def generate_document(self, payload):
        if not payload:
            return {'error': 'Invalid input, payload is required.'}, 400
        url = f'{self.BASE_URL}/job/generateDocument'
        response = requests.post(url, json=payload)
        if response.status_code == 201:
            return response.json()
        else:
            return {'error': 'Failed to generate document.'}, response.status_code

# Example usage:
# if __name__ == '__main__':
#     api = SmartCommsAPI()
#     document_payload = {
#         'customer_id': '12345',
#         'contract_details': {...},  # Add relevant contract details here
#     }
#     try:
#         document = api.generate_document(document_payload)
#         print('Document generated successfully:', document)
#     except Exception as e:
#         print('Error generating document:', e)
