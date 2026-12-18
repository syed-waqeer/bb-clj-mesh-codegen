import requests

class OrderSubmission:
    def __init__(self, base_url, order_id):
        self.base_url = base_url
        self.order_id = order_id

    def submit_order(self):
        if not self.order_id:
            return {'error': 'Invalid input, order_id is required.'}, 400
        url = f'{self.base_url}/tmf/productordermanagement/v5/productOrder/{self.order_id}'
        headers = {'Content-Type': 'application/json'}
        response = requests.patch(url, headers=headers)

        if response.status_code == 200:
            return response.json()
        else:
            return {'error': 'Error submitting order.'}, response.status_code

# Example usage:
# order_submission = OrderSubmission('https://api.example.com', '12345')
# result = order_submission.submit_order()
# print(result)
