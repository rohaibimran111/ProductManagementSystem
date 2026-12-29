import json
from product import Product


def save_products(products):
    data = []

    for product in products:
        product_data = {
            "product_id": product.product_id,
            "name": product.name,
            "price": product.price,
            "quantity": product.quantity,
            "category": product.category
        }

        data.append(product_data)

    with open("products.json", "w") as file:
        json.dump(data, file, indent=4)


def load_products():
    try:  
        with open("products.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []
    
    products = []

    for item in data:
        product = Product(
            item["product_id"],
            item["name"],
            item["price"],
            item["quantity"],
            item["category"]
        )

        products.append(product)

    return products