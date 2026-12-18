import requests

class CustomerServiceAccount:
    def __init__(self, base_url):
        self.base_url = base_url

    def get_cs_a_details(self, customer_id):
        if not customer_id:
            return {'error': 'Invalid input, customer_id is required.'}, 400
        url = f"{self.base_url}/services/apexrest/vlocity_cmt/v1/integrationprocedure/BT_GetCSADetails"
        headers = {
            'Content-Type': 'application/json',
            'Authorization': 'Bearer YOUR_ACCESS_TOKEN'
        }
        payload = {
            'customerId': customer_id
        }
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code == 200:
            return response.json()
        else:
            return {'error': 'Failed to get customer service account details.'}, response.status_code

# Example usage:
# if __name__ == '__main__':
#     csa = CustomerServiceAccount('https://api.example.com')
#     details = csa.get_cs_a_details('12345')
#     print(details)
