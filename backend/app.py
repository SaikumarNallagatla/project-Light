from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "Welcome to LightShop API!"})

@app.route('/products')
def products():
    return jsonify([
        {"id": 1, "name": "Laptop", "price": 499.99},
        {"id": 2, "name": "Smartphone", "price": 299.99}
    ])

@app.route('/cart')
def cart():
    return jsonify({"cart_items": []})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
