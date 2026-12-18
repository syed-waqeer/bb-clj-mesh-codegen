from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/bt/marketplace/status-callback-service/v1/status/tmf622/<string:id>', methods=['POST'])
def status_callback(id):
    data = request.json
    if not data:
        return jsonify({'error': 'Invalid input, data is required.'}), 400
    # Process the incoming status callback
    print(f'Received status for order {id}: {data}')
    return jsonify({'message': 'Status received', 'order_id': id}), 200

if __name__ == '__main__':
    app.run(debug=True)
