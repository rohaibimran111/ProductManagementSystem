from itertools import product

from product import Product
class Inventory:

    def __init__(self):
        self.products = []
    def add_product(self,product):
        for existing_product in self.products:
            if existing_product.product_id == product.product_id:
                print("Product ID already exists!")
                return
        self.products.append(product)
        print("Product added successfully")
    def show_products(self):
        for product in self.products:
            product.show_details()
    def search_product(self):
        search_term = input("Enter product name to search: ")
        for product in self.products:
            if product.name.lower() == search_term.lower():
                product.show_details()
                return
        print("Product not found.")
    def remove_product(self,):
        asked_product_id = int(input("Enter product ID to remove: "))
        for product in self.products:
            if product.product_id == asked_product_id:
                self.products.remove(product)
                print("Product removed successfully")
                return
        print("Product not found.")
    

