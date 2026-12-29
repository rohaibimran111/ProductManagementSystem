from inventory import Inventory
from product import Product
import product
from storage import save_products, load_products

inventory = Inventory()
inventory.products = load_products()
while True:
    print("1. Add Product\n2. Show All Products\n3. Search Product\n4. Remove Product \n5. Exit")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number!")
        continue
    if choice == 1:
         print("Add Product selected")
         try:
            product_id = int(input("Enter Product ID: "))

         except ValueError:
            print("Please enter a valid Product ID!")
            continue
         product_name = input("Enter Product Name: ")
         if not product_name.strip():
            print("Product name cannot be empty!")
            continue
         try:
            product_price = float(input("Enter Product Price: "))

         except ValueError:
            print("Please enter a valid number!")
            continue

         if product_price <= 0:
            print("Price must be greater than zero!")
 
         try:
            product_quantity = int(input("Enter Product Quantity: "))
         except ValueError:
            print("Please enter a valid number!")
            continue

         if product_quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

         try:
            product_category = input("Enter Product Category: ")
         except ValueError:
            print("Please enter a valid category!")
            continue

         if not product_category.strip():
            print("Product category cannot be empty!")
            continue

         product = Product(product_id, product_name, product_price, product_quantity, product_category)
         inventory.add_product(product)
         save_products(inventory.products)
    elif choice == 2:
        inventory.show_products()
    elif choice == 3:
        inventory.search_product()
        print("Search Product selected")
    elif choice == 4:
        print("Remove Product selected")
        inventory.remove_product()
        save_products(inventory.products)
    elif choice == 5:     
        break