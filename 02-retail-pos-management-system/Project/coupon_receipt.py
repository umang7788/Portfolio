# ******************************
# Class Coupon, Class Receipt
# Implemented by Adrina Umang Anak Nawang (103088)
# ******************************

from datetime import datetime

class Coupon:
    def __init__(self, code, discountAmount, expiryDate):
        self.code = code
        self.discountAmount = float(discountAmount)
        self.expiryDate = expiryDate

    # Apply the coupon to the transaction
    def apply(self, transaction):
        transaction.applyCoupon(self.getDiscountValue())

    # Cehck whether the coupon is valid by checking the expiry date (the discount amount must be positive)
    def validate(self):
        return datetime.now() <= self.expiryDate and self.discountAmount > 0

    # Returns the discount amount for use in calculations
    def getDiscountValue(self):
        return self.discountAmount

class CouponCatalog:
    def __init__(self):
        self._couponList = []

    # Add new coupon to the catalog
    def addCoupon(self, coupon):
        self._couponList.append(coupon)

    # Searches for a coupon by its code
    def getCoupon(self, code):
        for c in self._couponList:
            if c.code == code:
                return c
        return None

    # Print all the coupon
    def viewCoupons(self):
        print("Code\tDiscount\tExpiry")
        for c in self._couponList:
            print(f"{c.code}\tRM{c.discountAmount:.2f}\t{c.expiryDate.date()}")

class Receipt:
    def __init__(self, transDetails, receiptid, dateIssued):
        self.transDetails = transDetails
        self.receiptid = receiptid
        self.dateIssued = dateIssued

    # Builds a formatted receipt as a list of strings
    def formatReceipt(self):
        lines = []
        lines.append("\n===== RECEIPT =====")
        lines.append(f"Receipt ID: {self.receiptid}")
        lines.append(f"Date Issued: {self.dateIssued.strftime('%Y-%m-%d %H:%M')}")
        lines.append(f"Transaction Type: {self.transDetails.get('type')}")
        lines.append(f"Transaction ID: {self.transDetails.get('id')}")
        lines.append("Item\tQuantity\tPrice\tSubtotal")
        for item in self.transDetails.get("items", []):
            lines.append(f"{item.product.name}\t{item.qty}\tRM{item.product.price:.2f}\tRM{item.subtotal:.2f}")
        lines.append("--------------------")
        amount = self.transDetails.get("amount", 0.0)
        pm = self.transDetails.get("paymentMethod", "N/A")
        if self.transDetails.get("type") == "Sale":
            lines.append(f"Total Paid: RM{amount:.2f} ({pm})")
        else:
            lines.append(f"Refund Issued: RM{amount:.2f} by ({pm})")
        lines.append("====================")
        return "\n".join(lines)

    # Print the formatted receipt
    def printReceipt(self):
        print(self.formatReceipt())

    # Simulates emailling the receipt to the customer
    def emailReceipt(self, email):
        print(f"Receipt {self.receiptid} emailed to {email}.")
