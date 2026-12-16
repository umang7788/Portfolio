# ******************************
# Class SaleTransaction, Class ReturnTransaction
# Implemented by Victoria Ngui Fong Eik (106647)
# ******************************
from datetime import datetime

class SaleItem:
    def __init__(self, product, qty):
        self.product = product
        self.qty = int(qty)

    @property # Property method (access like an attribute)
    def subtotal(self):
        return self.product.price * self.qty

class SaleTransaction:
    def __init__(self, transid):
        self.items = []
        self.total = 0.0
        self.transid = transid
        self.transDate = datetime.now() # timestamp for transaction was created
        self.cashierid = None
        self.paymentMethod = None
        self.paymentid = None

    # Addproducts to the transaction
    def scanItem(self, product, qty, inventory):
        if inventory.deductStock(product.id, qty):
            item = SaleItem(product, qty)
            self.items.append(item)
            self.total += item.subtotal
            print(f"Scanned {qty} x {product.name} (RM{item.subtotal:.2f})")
        else:
            print("Invalid product or insufficient stock.")

    # Apply coupon for discount
    def applyCoupon(self, discountAmount):
        discountAmount = float(discountAmount)
        if discountAmount > 0 and discountAmount <= self.total:
            self.total -= discountAmount
        elif discountAmount > self.total:
            print("Coupon exceeds total; applying up to total.")
            self.total = 0.0

    # Print and returns the final total
    def calculateTotal(self):
        print(f"Total: RM{self.total:.2f}")
        return self.total

class ReturnTransaction:
    def __init__(self, returnid):
        self.items = []
        self.refundAmount = 0.0
        self.returnid = returnid
        self.returnDate = datetime.now() # timestamp when return was created
        self.cashierid = None
        self.paymentMethod = None
        self.paymentid = None

    # Add product to return transaction
    def addReturnItem(self, product, qty, inventory):
        item = SaleItem(product, qty)
        self.items.append(item)
        self.refundAmount += item.subtotal
        inventory.addStock(product.id, qty)
        print(f"Return {qty} x {product.name} (RM{item.subtotal:.2f})")

    # Print and returns the total refund amount
    def calculateRefund(self):
        print(f"Refund: RM{self.refundAmount:.2f}")
        return self.refundAmount

    # Validated that the return is legitimate (must have at least one item and a positive refund amount)
    def validateReturn(self):
        return len(self.items) > 0 and self.refundAmount > 0
