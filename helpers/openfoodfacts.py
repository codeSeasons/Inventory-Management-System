import requests

def get_product_by_barcode(barcode):
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        if data.get("status") == 1:
            product = data.get("product", {})
            return {
                "product_name": product.get("product_name", ""),
                "brand": product.get("brands", ""),
                "ingredients_text": product.get("ingredients_text", ""),
                "barcode": barcode
            }
        else:
            return None

    except Exception as e:
        print("Error talking to OpenFoodFacts:", e)
        return None


def get_product_by_name(name):
    url = f"https://world.openfoodfacts.org/cgi/search.pl?search_terms={name}&search_simple=1&action=process&json=1"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        products = data.get("products", [])

        if len(products) > 0:
            first_product = products[0]
            return {
                "product_name": first_product.get("product_name", ""),
                "brand": first_product.get("brands", ""),
                "ingredients_text": first_product.get("ingredients_text", ""),
                "barcode": first_product.get("code", "")
            }
        else:
            return None

    except Exception as e:
        print("Error talking to OpenFoodFacts:", e)
        return None