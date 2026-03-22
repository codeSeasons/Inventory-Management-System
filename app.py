from flask import Flask, jsonify, request
from helpers.openfoodfacts import get_product_by_barcode, get_product_by_name

app = Flask(__name__)

inventory = [
    {
        "id": 1,
        "product_name": "Organic Almond Milk",
        "brand": "Silk",
        "price": 4.99,
        "stock": 15,
        "barcode": "1234567890123",
        "ingredients_text": "Filtered water, almonds, cane sugar"
    },
    {
        "id": 2,
        "product_name": "Peanut Butter",
        "brand": "Jif",
        "price": 3.49,
        "stock": 20,
        "barcode": "9876543210987",
        "ingredients_text": "Roasted peanuts, sugar, molasses"
    }
]

@app.route("/")
def home():
    return jsonify({"message": "Inventory API is running"}), 200

@app.route("/inventory", methods=["GET"])
def get_all_inventory():
    return jsonify(inventory), 200

@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_one_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            return jsonify(item), 200
    return jsonify({"error": "Item not found"}), 404

@app.route("/inventory", methods=["POST"])
def add_item():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data provided"}), 400

    new_id = 1
    if len(inventory) > 0:
        new_id = inventory[-1]["id"] + 1

    new_item = {
        "id": new_id,
        "product_name": data.get("product_name", ""),
        "brand": data.get("brand", ""),
        "price": data.get("price", 0),
        "stock": data.get("stock", 0),
        "barcode": data.get("barcode", ""),
        "ingredients_text": data.get("ingredients_text", "")
    }

    inventory.append(new_item)
    return jsonify(new_item), 201

@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):
    data = request.get_json()

    for item in inventory:
        if item["id"] == item_id:
            if "product_name" in data:
                item["product_name"] = data["product_name"]
            if "brand" in data:
                item["brand"] = data["brand"]
            if "price" in data:
                item["price"] = data["price"]
            if "stock" in data:
                item["stock"] = data["stock"]
            if "barcode" in data:
                item["barcode"] = data["barcode"]
            if "ingredients_text" in data:
                item["ingredients_text"] = data["ingredients_text"]

            return jsonify(item), 200

    return jsonify({"error": "Item not found"}), 404

@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            inventory.remove(item)
            return jsonify({"message": "Item deleted successfully"}), 200

    return jsonify({"error": "Item not found"}), 404

@app.route("/search", methods=["GET"])
def search_openfoodfacts():
    barcode = request.args.get("barcode")
    name = request.args.get("name")

    if barcode:
        product = get_product_by_barcode(barcode)
        if product:
            return jsonify(product), 200
        return jsonify({"error": "Product not found from barcode"}), 404

    if name:
        product = get_product_by_name(name)
        if product:
            return jsonify(product), 200
        return jsonify({"error": "Product not found from name"}), 404

    return jsonify({"error": "Please provide barcode or name"}), 400

if __name__ == "__main__":
    app.run(debug=True)