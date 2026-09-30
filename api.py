from flask import Flask, jsonify, request
from models import get_all_products, get_product_by_id, create_product, update_product, delete_product

app = Flask(__name__)

@app.route("/products")
def products():
    prod = get_all_products()
    return jsonify(prod), 200

@app.route("/products/<int:prod_id>")
def get_prod_id(prod_id):
    prod = get_product_by_id(prod_id)
    if prod == None:
        return jsonify({"message" : "product not found"}), 404
    else:
        return jsonify(prod), 200

@app.route("/products", methods=["POST"])
def add_product():
    data = request.get_json()
    name = data.get('name')
    category = data.get('category')
    price = data.get('price')
    stock = data.get('stock')
    brand = data.get('brand')

    if not name or not category or not price or not stock or not brand:
        return jsonify({
            "message": "Missing required product data"
        }), 400
    else:
        create = create_product(name, category, price, stock, brand)
        return jsonify({
            "product_id": create,
            "message": "Product created successfully",
        }), 201

@app.route("/products/<int:product_id>", methods=["PUT"])
def update_product_api(product_id):
    product = get_product_by_id(product_id)
    if product == None:
        return jsonify({"message": "Product not exists"}), 404
    else:
        data = request.get_json()
        name = data.get('name')
        category = data.get('category')
        price = data.get('price')
        stock = data.get('stock')
        brand = data.get('brand')
        if not name or not category or not price or not stock or not brand:
            return jsonify({"message": "Missing required product data"}), 400
        else:
            update_product(name, category, price, stock, brand, product_id)
            return jsonify({
                "product_id": product_id,
                "message": "Product updated successfully"
            }), 200

@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product_api(product_id):
    product = get_product_by_id(product_id)
    if product:
        delete_product(product_id)
        return jsonify({
            "product_id": product_id,
            "message": "Product deleted successfully"
        }), 200
    else:
        return jsonify({"message": "Product not exists"}), 404

@app.route("/database-check")
def db_check():
    get_all_products()

    return jsonify({
        'message': 'Database connection is working',
    }), 200

@app.route("/health")
def health():
    result = {
        'api_run': True,
        'status': 200
    }
    return result

app.run()