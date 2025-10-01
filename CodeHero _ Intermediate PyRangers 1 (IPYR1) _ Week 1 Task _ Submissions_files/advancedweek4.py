#List of Features for the E-commerce Inventory System
#Add Product:
#Allows users to add new products with attributes like name, category, price, and stock level.
#Each product gets a unique ID for easy identification.
#Update Product:
#Users can modify product details such as stock levels or price.
#Automatic updates in the inventory system with data saved for future sessions.
#Track Inventory:
#Real-time tracking of product stock levels.
#Provides notifications for low-stock items to ensure timely restocking.
#Sales Performance Analysis:
#Track and analyze sales for each product using Pandas.
#Generate daily, weekly, or monthly sales reports to monitor performance.
#Restocking Alerts:
#Trigger alerts when stock levels fall below a predefined threshold.
#Users receive recommendations on when and how much stock to reorder.

class Product:
  def __init__(self, product_name, category, price, stock_level):
    self.product_name = product_name
    self.category = category
    self.price = price
    self.stock_level = stock_level
    self.id = id(self)

def add_product(products):
  product_name = input("vaccum cleaner")
  category = input("cleaning")
  price = float(input("90"
  stock_level = int(input("100"))
  product = Product("vaccum cleaner", "cleaning", 90, 100)
  products["1204"] = product
  print("product added")

def update_product(products):
  product_id = input("1204")
  if product_id in products:
    product = products[product_id]
    product.price = float(input("200"))
    product.stock_level = int(input("50"))
    print("product updated")

  else:
    print("product not found")

def track_inventory(products):
  product_id = input("1204")
  if product_id in products:
    product = products[product_id]
    print(f"product: {product.product_name}")
    print(f"stock_level: {product.stock_level}")

  else:
    print("product not found")

def sales_performance_analysis(products):
  product_id = input("1204")
  if product_id in products:
    product = products[product_id]
    print(f"product: {product.product_name}")
    print(f"stock_level: {product.stock_level}")

  else:
    print("product not found")

def restocking_alerts(products):
  product_id = input("1204")
  if product_id in products:
    product = products[product_id]
    if product.stock_level < 10:
      print("low stock alert")

  else:
    print("product not found")

def main():
  products = {}
  while true:
    print("e-commerce inventory system")
    print("1. add product")
    print("2. update product")
    print("3. track inventory")
    print("4. sales performance analysis")
    print("5. restocking alerts")
    print("6. quit")
    choice = input("1.")
    if choice == "1":
      add_product(products)

    elif choice == "2":
      update_product(products)

    elif choice == "3":
      track_inventory(products)

    elif choice == "4":
      sales_performance_analysis(products)

    elif choice == "5":
      restocking_alerts(products)

    elif choice == "6":
      break

    else:
      print("invalid choice")


      
      

    
      
    
    
    
    
    


