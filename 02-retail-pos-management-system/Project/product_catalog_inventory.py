# ******************************
# Class Product, Class Catalog, Class Inventory
# Implemented by Rosfanida Anak Benjamin
# ******************************

from datetime import datetime # Python library - Used to record when the caatalog was last updated

class Product:
    def __init__(self, pid, name, price):
        self.id = pid
        self.name = name
        self.price = float(price)

    # Print prodduct details
    def display(self):
        print(f"{self.id} - {self.name}: RM{self.price:.2f}")

    # Update product's price
    def updatePrice(self, new_price):
        self.price = float(new_price)
        print(f"Price updated for {self.name}: RM{self.price:.2f}")

    # Check how many units of the product are available
    def checkAvailability(self, inventory):
        return inventory.getStock(self.id)

class Catalog:
    def __init__(self):
        self.productList = []
        self.lastUpdated = None
        self.categoryList = []

    # Search for product by ID
    def getProduct(self, productId):
        for p in self.productList:
            if p.id == productId:
                return p
        return None

    # Add new product to catalog
    def addProduct(self, product):
        self.productList.append(product)
        self.lastUpdated = datetime.now()

    # Removes product by ID
    def removeProduct(self, productId):
        product = self.getProduct(productId)
        if product:
            self.productList.remove(product)
            self.lastUpdated = datetime.now()
            return True
        return False

    # Prints all products in catalog with stock levels
    def viewProductList(self, inventory):
        print("ID\tName\tPrice\tQuantity")
        for p in self.productList:
            qty = inventory.getStock(p.id)
            print(f"{p.id}\t{p.name}\tRM{p.price:.2f}\t{qty}")

class Inventory:
    def __init__(self, minStock = 0, location = "Main Store"):
        self.stockLevel = {}
        self.minStock = minStock
        self.location = location

    # Add stock for a product
    def addStock(self, productId, qty):
        self.stockLevel[productId] = self.stockLevel.get(productId, 0) + int(qty)

    # Deduct stock when product is sold
    def deductStock(self, productId, qty):
        current = self.stockLevel.get(productId, 0)
        qty = int(qty)
        if current >= qty:
            self.stockLevel[productId] = current - qty
            return True
        print("Not enough stock!")
        return False

    # Returns current stock level for a product
    def getStock(self, productId):
        return self.stockLevel.get(productId, 0) # If product not found, returns 0
