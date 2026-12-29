
# project management system
class Product():
    def __init__(self,product_id,name,price,quantity, category):
        self.product_id=product_id
        self.name=name
        self.price=price
        self.quantity=quantity
        self.category=category
    def show_details(self):
        print(self.product_id)
        print(self.name)
        print(self.price)
        print(self.quantity)
        print(self.category)
    def update_price(self,new_price):
        if new_price>0:
            self.price=new_price
            print("Price update successfully")
        else:
            print("Invalid price")
    def update_quantity(self,new_quantity):
        if new_quantity>0:
            self.quantity=new_quantity
            print("Quantity update successfully")
        else:
            print("Invalid quantity")        
    def apply_discount(self,discount):
        if 0<=discount<=100:
            self.price=self.price-(self.price*discount/100)
            print("Discount applied successfully")
        else:
            print("Invalid discount")


# product1=Product(101,"Rice",1500,50,"Grocery")
# product1.show_details()