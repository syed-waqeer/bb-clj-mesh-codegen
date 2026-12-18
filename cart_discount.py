import requests

class CartDiscountService:
    BASE_URL = 'https://api.example.com/v1/discount-service'

    def __init__(self, api_key):
        self.api_key = api_key

    def apply_discount(self, cart_id, discount_code):
        if not cart_id or not discount_code:
            return {'error': 'Invalid input, cart_id and discount_code are required.'}, 400
        url = f'{self.BASE_URL}/cart-discount/'
        headers = {'Authorization': f'Bearer {self.api_key}', 'Content-Type': 'application/json'}
        payload = {'cart_id': cart_id, 'discount_code': discount_code}

        response = requests.post(url, json=payload, headers=headers)

        if response.status_code == 200:
            return response.json()
        else:
            return {'error': 'Failed to apply discount.'}, response.status_code

# Example usage:
# service = CartDiscountService(api_key='your_api_key')
# result = service.apply_discount(cart_id='12345', discount_code='SUMMER21')
# print(result)
